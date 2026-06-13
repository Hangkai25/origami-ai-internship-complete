from pathlib import Path
import sys, json
import numpy as np
ROOT = Path(__file__).resolve().parents[1]
sys.path.append(str(ROOT))
from models.pic2_pipeline import PIC2Pipeline
from utils.audit import SEOMAuditChain
from utils.plotting import ensure_results_dir, save_bar_plot

def main():
    np.random.seed(11)
    out = ensure_results_dir(ROOT/"results")
    pipeline = PIC2Pipeline()
    audit = SEOMAuditChain()
    timing_acc = {}
    pos = (0,0)
    for step in range(200):
        obs = {"position": pos, "goal": (9,9), "sensor": float(np.sin(step/20)), "sensor_reference": 0.0, "sensor_age": step % 12}
        result = pipeline.step(obs)
        action = result.action
        pos = (max(0,min(9,pos[0]+action[0])), max(0,min(9,pos[1]+action[1])))
        audit.log(obs, action, result.metadata.get("rules_checked", []), result.metadata.get("seom_passed", True), result.observation.get("sigma_total", 0))
        for k, v in result.metadata["timings_ms"].items():
            timing_acc.setdefault(k, []).append(v)
    ok, idx = audit.verify()
    avg = {k: float(np.mean(v)) for k,v in timing_acc.items()}
    save_bar_plot(list(avg.keys()), list(avg.values()), "Integrated Pipeline Latency Breakdown", "ms", out/"integrated_latency_breakdown.png")
    metrics = {"audit_chain_valid": ok, "audit_failure_index": idx, "average_timings_ms": avg, "final_position": pos}
    (out/"integration_metrics.json").write_text(json.dumps(metrics, indent=2), encoding="utf-8")
    print(json.dumps(metrics, indent=2))

if __name__ == "__main__":
    main()
