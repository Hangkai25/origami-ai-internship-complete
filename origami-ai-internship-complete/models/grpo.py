import numpy as np

def grpo_advantage(rewards):
    rewards = np.asarray(rewards, dtype=float)
    return (rewards - rewards.mean()) / (rewards.std() + 1e-8)

class GRPOSelector:
    def __init__(self, group_size=16):
        self.group_size = group_size

    def score_action(self, state, action, goal):
        x, y = state["position"]
        nx, ny = x + action[0], y + action[1]
        distance = abs(goal[0] - nx) + abs(goal[1] - ny)
        step_penalty = 0.05 * (abs(action[0]) + abs(action[1]))
        return -distance - step_penalty + np.random.normal(0, 0.05)

    def select(self, state, candidate_actions, goal):
        candidates = list(candidate_actions)[: self.group_size]
        rewards = np.array([self.score_action(state, a, goal) for a in candidates])
        advantages = grpo_advantage(rewards)
        best_idx = int(np.argmax(advantages))
        return candidates[best_idx], {
            "candidate_rewards": rewards.tolist(),
            "advantages": advantages.tolist(),
            "selected_index": best_idx,
        }
