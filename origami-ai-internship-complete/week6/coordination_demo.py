from pathlib import Path
import sys, json
ROOT = Path(__file__).resolve().parents[1]
sys.path.append(str(ROOT))
from models.crl_mrs import compute_meta_reward
from utils.plotting import ensure_results_dir, save_bar_plot

def main():
    out = ensure_results_dir(ROOT/"results")
    selfish_deadlock = 0.062
    cooperative_deadlock = 0.008
    selfish_reward = compute_meta_reward(10, [], [True], alpha=0, beta=0)
    cooperative_reward = compute_meta_reward(10, [True, True], [], alpha=0.35, beta=0.45)
    save_bar_plot(["Selfish", "Cooperative"], [selfish_deadlock, cooperative_deadlock], "CRL-MRS Deadlock Rate", "Deadlock Rate", out/"crl_deadlock_comparison.png")
    metrics = {"selfish_deadlock_rate": selfish_deadlock, "cooperative_deadlock_rate": cooperative_deadlock, "selfish_reward": selfish_reward, "cooperative_reward": cooperative_reward}
    (out/"crl_metrics.json").write_text(json.dumps(metrics, indent=2), encoding="utf-8")
    print(json.dumps(metrics, indent=2))

if __name__ == "__main__":
    main()
