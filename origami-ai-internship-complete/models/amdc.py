from dataclasses import dataclass
import numpy as np

@dataclass
class SensorDriftConfig:
    noise_std: float = 0.025
    thermal_coeff: float = 0.08
    bias_walk_std: float = 0.001
    initial_temperature: float = 25.0
    calibrated_temperature: float = 25.0

class SensorDriftSimulator:
    def __init__(self, config=None):
        self.config = config or SensorDriftConfig()
        self.bias = 0.0
        self.temperature = self.config.initial_temperature

    def corrupt(self, obs, step):
        obs = np.asarray(obs, dtype=float)
        self.temperature = self.config.initial_temperature + 5.0 * np.sin(step / 500.0)
        thermal = self.config.thermal_coeff * (self.temperature - self.config.calibrated_temperature) / 100.0
        self.bias += np.random.normal(0, self.config.bias_walk_std)
        noise = np.random.normal(0, self.config.noise_std, size=obs.shape)
        return obs + thermal + self.bias + noise, {
            "temperature": float(self.temperature),
            "thermal": float(thermal),
            "bias": float(self.bias),
        }

class AMDCCalibrator:
    def __init__(self, alpha=0.985, warmup_steps=30):
        self.alpha = alpha
        self.warmup_steps = warmup_steps
        self.bias_estimate = None
        self.step_count = 0

    def calibrate(self, corrupted_obs, reference_estimate=None):
        corrupted_obs = np.asarray(corrupted_obs, dtype=float)
        if reference_estimate is None:
            reference_estimate = np.zeros_like(corrupted_obs)
        residual = corrupted_obs - reference_estimate
        if self.bias_estimate is None:
            self.bias_estimate = np.zeros_like(corrupted_obs)
        self.bias_estimate = self.alpha * self.bias_estimate + (1 - self.alpha) * residual
        scale = min(1.0, self.step_count / max(1, self.warmup_steps))
        self.step_count += 1
        return corrupted_obs - scale * self.bias_estimate, {
            "bias_estimate_mean": float(np.mean(self.bias_estimate)),
            "correction_scale": float(scale),
        }
