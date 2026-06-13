from dataclasses import dataclass, field
from typing import Any, Dict
import time
import numpy as np

from models.amdc import AMDCCalibrator
from models.stum import STUMUncertainty
from models.grpo import GRPOSelector
from models.seom import GridWorldSafety
from models.htd_irl import HTDPlanner
from models.crl_mrs import compute_meta_reward

@dataclass
class PipelineOutput:
    observation: Dict[str, Any]
    action: Any = None
    metadata: Dict[str, Any] = field(default_factory=dict)

class PIC2Pipeline:
    def __init__(self):
        self.timings_ms = {}
        self.amdc = AMDCCalibrator()
        self.stum = STUMUncertainty()
        self.planner = HTDPlanner()
        self.grpo = GRPOSelector(group_size=16)
        self.safety = GridWorldSafety(size=10)

    def _time_step(self, name, fn, *args, **kwargs):
        start = time.perf_counter_ns()
        result = fn(*args, **kwargs)
        self.timings_ms[name] = (time.perf_counter_ns() - start) / 1e6
        return result

    def amdc_calibrate(self, obs):
        if "sensor" not in obs:
            return obs
        corrected, meta = self.amdc.calibrate(np.array([obs["sensor"]]), np.array([obs.get("sensor_reference", 0.0)]))
        out = dict(obs)
        out["sensor_calibrated"] = float(corrected[0])
        out["amdc"] = meta
        return out

    def stum_uncertainty(self, obs):
        base = obs.get("sensor_calibrated", obs.get("sensor", 0.0))
        predictions = np.array([[base + np.random.normal(0, 0.03)] for _ in range(5)])
        meta = self.stum.evaluate(predictions, delta_t=obs.get("sensor_age", 0))
        out = dict(obs)
        out.update(meta)
        return out

    def htd_irl_plan(self, obs):
        out = dict(obs)
        out["plan"] = self.planner.plan(obs.get("goal_name", "deliver_medication"))
        return out

    def grpo_decide(self, obs):
        actions = [(1,0), (0,1), (-1,0), (0,-1), (0,0)]
        state = {"position": obs.get("position", (0, 0))}
        goal = obs.get("goal", (9, 9))
        action, meta = self.grpo.select(state, actions, goal)
        return action, meta

    def seom_check(self, action_and_meta, obs):
        action, meta = action_and_meta
        state = {"position": obs.get("position", (0, 0))}
        passed, rules, _ = self.safety.check(state, action)
        if not passed or obs.get("alert_level") == "HIGH":
            action = (0, 0)
        meta["seom_passed"] = bool(passed)
        meta["rules_checked"] = rules
        return action, meta

    def crl_mrs_coordinate(self, action_and_meta, obs):
        action, meta = action_and_meta
        meta_reward = compute_meta_reward(-1.0, [action == (0, 0)], [not meta.get("seom_passed", True)])
        meta["crl_mrs_meta_reward"] = meta_reward
        return action, meta

    def step(self, obs):
        obs = self._time_step("AMDC", self.amdc_calibrate, obs)
        obs = self._time_step("STUM", self.stum_uncertainty, obs)
        obs = self._time_step("HTD_IRL", self.htd_irl_plan, obs)
        action_meta = self._time_step("GRPO", self.grpo_decide, obs)
        action_meta = self._time_step("SEOM", self.seom_check, action_meta, obs)
        action, meta = self._time_step("CRL_MRS", self.crl_mrs_coordinate, action_meta, obs)
        meta["timings_ms"] = dict(self.timings_ms)
        return PipelineOutput(observation=obs, action=action, metadata=meta)
