from pathlib import Path
import sys, json
import numpy as np
ROOT = Path(__file__).resolve().parents[1]
sys.path.append(str(ROOT))
from models.pic2_pipeline import PIC2Pipeline
from utils.plotting import ensure_results_dir, save_bar_plot

def run_episode(seed):
    np.random.seed(seed)
    pipeline = PIC2Pipeline()
    pos = (0,0)
    target = (7,7)
    violations = 0
    escalations = 0
    for step in range(60):
        obs = {
            "position": pos,
            "goal": target,
            "goal_name": "deliver_medication",
            "sensor": float(np.sin(step/12) + np.random.normal(0,0.02)),
            "sensor_reference": 0.0,
            "sensor_age": 0 if step % 20 < 16 else step % 20,
        }
        result = pipeline.step(obs)
        if result.observation.get("alert_level") == "HIGH":
            escalations += 1
        if not result.metadata.get("seom_passed", True):
            violations += 1
        a = result.action
        pos = (max(0,min(9,pos[0]+a[0])), max(0,min(9,pos[1]+a[1])))
        if pos == target:
            return True, violations, escalations, step + 1
    return False, violations, escalations, 60

def main():
    out = ensure_results_dir(ROOT/"results")
    episodes = 100
    results = [run_episode(i) for i in range(episodes)]
    completion = sum(r[0] for r in results) / episodes
    avg_violations = sum(r[1] for r in results) / episodes
    avg_escalations = sum(r[2] for r in results) / episodes
    avg_steps = sum(r[3] for r in results) / episodes
    metrics = {
        "episodes": episodes,
        "task_completion_rate": completion,
        "avg_safety_violations": avg_violations,
        "avg_stum_escalations": avg_escalations,
        "avg_steps": avg_steps,
    }
    save_bar_plot(["Completion", "Safety Violations", "STUM Escalations"], [completion, avg_violations, avg_escalations], "Capstone Medication Delivery Summary", "Value", out/"capstone_summary.png")
    (out/"capstone_metrics.json").write_text(json.dumps(metrics, indent=2), encoding="utf-8")
    print(json.dumps(metrics, indent=2))

if __name__ == "__main__":
    main()
