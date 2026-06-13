import numpy as np
from models.grpo import grpo_advantage

def test_grpo_advantage_mean_zero():
    adv = grpo_advantage(np.array([1.0, 2.0, 3.0]))
    assert abs(float(np.mean(adv))) < 1e-6
