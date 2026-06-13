from pathlib import Path
import sys, json
import numpy as np
ROOT = Path(__file__).resolve().parents[1]
sys.path.append(str(ROOT))
from models.grpo import GRPOSelector
from utils.plotting import ensure_results_dir, save_bar_plot

def evaluate(group_size, trials=200):
    selector = GRPOSelector(group_size=group_size)
    actions = [(1,0),(0,1),(-1,0),(0,-1),(0,0)] * 8
    rewards = []
    for _ in range(trials):
        state = {"position": (np.random.randint(0,9), np.random.randint(0,9))}
        action, _ = selector.select(state, actions, (9,9))
        nx, ny = state["position"][0] + action[0], state["position"][1] + action[1]
        rewards.append(-(abs(9-nx)+abs(9-ny)))
    return float(np.mean(rewards))

def main():
    np.random.seed(9)
    out = ensure_results_dir(ROOT/"results")
    sizes = [4,8,16,32]
    scores = [evaluate(s) for s in sizes]
    save_bar_plot([str(s) for s in sizes], scores, "GRPO Group Size Sensitivity", "Average Score", out/"grpo_group_size.png")
    metrics = {"group_sizes": sizes, "average_scores": scores}
    (out/"grpo_metrics.json").write_text(json.dumps(metrics, indent=2), encoding="utf-8")
    print(json.dumps(metrics, indent=2))

if __name__ == "__main__":
    main()
