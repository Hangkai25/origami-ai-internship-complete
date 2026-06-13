import numpy as np

def rmse(prediction, target) -> float:
    prediction = np.asarray(prediction, dtype=float)
    target = np.asarray(target, dtype=float)
    if prediction.shape != target.shape:
        raise ValueError(f"Shape mismatch: {prediction.shape} vs {target.shape}")
    return float(np.sqrt(np.mean((prediction - target) ** 2)))

def percent_improvement(before: float, after: float) -> float:
    if before == 0:
        return 0.0
    return float((before - after) / before * 100.0)
