from pathlib import Path
import sys, json
import numpy as np
ROOT = Path(__file__).resolve().parents[1]
sys.path.append(str(ROOT))
from models.stum import STUMUncertainty
from utils.plotting import ensure_results_dir, save_line_plot, save_bar_plot

def main():
    np.random.seed(7)
    out = ensure_results_dir(ROOT / "results")
    stum = STUMUncertainty()
    total, spatial, temporal, alerts = [], [], [], []
    for step in range(500):
        dropout_age = 0 if step % 90 < 65 else step % 90 - 65
        base = np.sin(step / 50)
        preds = np.array([[base + np.random.normal(0, 0.03 + 0.002 * dropout_age)] for _ in range(5)])
        m = stum.evaluate(preds, dropout_age)
        spatial.append(m["sigma_spatial"]); temporal.append(m["sigma_temporal"]); total.append(m["sigma_total"]); alerts.append(m["alert_level"])
    counts = {k: alerts.count(k) for k in ["LOW","MEDIUM","HIGH"]}
    save_line_plot({"spatial": spatial, "temporal": temporal, "total": total}, "STUM Uncertainty Components", "Step", "Sigma", out/"stum_uncertainty_plot.png")
    save_bar_plot(list(counts.keys()), list(counts.values()), "STUM Alert Gate Counts", "Count", out/"stum_alert_counts.png")
    (out/"stum_metrics.json").write_text(json.dumps(counts, indent=2), encoding="utf-8")
    print(json.dumps(counts, indent=2))

if __name__ == "__main__":
    main()
