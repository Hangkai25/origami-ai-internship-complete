from pathlib import Path
import sys, json
import numpy as np
ROOT = Path(__file__).resolve().parents[1]
sys.path.append(str(ROOT))
from models.amdc import SensorDriftSimulator, AMDCCalibrator
from utils.metrics import rmse, percent_improvement
from utils.plotting import ensure_results_dir, save_line_plot, save_bar_plot

def main():
    np.random.seed(42)
    out = ensure_results_dir(ROOT / "results")
    steps = 1000
    x = np.arange(steps)
    clean = 0.5 * np.sin(x / 80.0) + 0.2 * np.cos(x / 35.0)
    drift = SensorDriftSimulator()
    cal = AMDCCalibrator()
    corrupted, calibrated = [], []
    for i in range(steps):
        c, _ = drift.corrupt(np.array([clean[i]]), i)
        corrected, _ = cal.calibrate(c, np.array([clean[max(0, i-1)]]))
        corrupted.append(float(c[0])); calibrated.append(float(corrected[0]))
    before, after = rmse(corrupted, clean), rmse(calibrated, clean)
    metrics = {"rmse_before": before, "rmse_after": after, "improvement_percent": percent_improvement(before, after)}
    save_line_plot({"clean": clean, "corrupted": corrupted}, "Sensor Drift Simulation", "Step", "Sensor", out/"sensor_drift_plot.png")
    save_line_plot({"clean": clean, "corrupted": corrupted, "calibrated": calibrated}, "AMDC Calibration", "Step", "Sensor", out/"calibration_plot.png")
    save_bar_plot(["Before", "After"], [before, after], "RMSE Before vs After Calibration", "RMSE", out/"rmse_comparison.png")
    (out/"calibration_metrics.json").write_text(json.dumps(metrics, indent=2), encoding="utf-8")
    print(json.dumps(metrics, indent=2))

if __name__ == "__main__":
    main()
