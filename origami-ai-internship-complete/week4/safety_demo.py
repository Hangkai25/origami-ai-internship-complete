from pathlib import Path
import sys, json
import numpy as np
ROOT = Path(__file__).resolve().parents[1]
sys.path.append(str(ROOT))
from models.seom import GridWorldSafety
from utils.plotting import ensure_results_dir, save_line_plot, save_bar_plot

def run_episode(use_seom=True, steps=80):
    safety = GridWorldSafety()
    pos = (0, 0)
    violations = 0
    for _ in range(steps):
        actions = [(1,0),(0,1),(-1,0),(0,-1),(0,0)]
        if use_seom:
            action, ok, _ = safety.filter_action({"position": pos}, actions)
        else:
            action = actions[np.random.randint(len(actions))]
            ok, _, _ = safety.check({"position": pos}, action)
        if not ok:
            violations += 1
        ok2, _, new_pos = safety.check({"position": pos}, action)
        if ok2:
            pos = new_pos
        if pos == (9,9):
            break
    return violations

def main():
    np.random.seed(3)
    out = ensure_results_dir(ROOT/"results")
    eps = 120
    no = [run_episode(False) for _ in range(eps)]
    yes = [run_episode(True) for _ in range(eps)]
    save_line_plot({"without_SEOM": no, "with_SEOM": yes}, "SEOM Safety Violations per Episode", "Episode", "Violations", out/"seom_safety_rate.png")
    save_bar_plot(["Without SEOM", "With SEOM"], [sum(no)/eps, sum(yes)/eps], "Average Safety Violations", "Violations", out/"seom_violation_average.png")
    metrics = {"avg_violations_without_seom": sum(no)/eps, "avg_violations_with_seom": sum(yes)/eps}
    (out/"seom_metrics.json").write_text(json.dumps(metrics, indent=2), encoding="utf-8")
    print(json.dumps(metrics, indent=2))

if __name__ == "__main__":
    main()
