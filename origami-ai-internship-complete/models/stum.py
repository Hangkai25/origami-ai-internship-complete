import numpy as np

class STUMUncertainty:
    def __init__(self, low=0.10, high=0.20, sigma0=0.03, temporal_k=0.08):
        self.low = low
        self.high = high
        self.sigma0 = sigma0
        self.temporal_k = temporal_k

    def spatial_uncertainty(self, predictions):
        predictions = np.asarray(predictions, dtype=float)
        return float(np.std(predictions, axis=0).mean())

    def temporal_uncertainty(self, delta_t):
        return float(self.sigma0 * np.exp(self.temporal_k * delta_t))

    def combine(self, sigma_spatial, sigma_temporal):
        return float(np.sqrt(sigma_spatial ** 2 + sigma_temporal ** 2))

    def alert_level(self, sigma_total):
        if sigma_total < self.low:
            return "LOW"
        if sigma_total < self.high:
            return "MEDIUM"
        return "HIGH"

    def evaluate(self, predictions, delta_t):
        spatial = self.spatial_uncertainty(predictions)
        temporal = self.temporal_uncertainty(delta_t)
        total = self.combine(spatial, temporal)
        return {
            "sigma_spatial": spatial,
            "sigma_temporal": temporal,
            "sigma_total": total,
            "alert_level": self.alert_level(total),
        }
