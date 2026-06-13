def compute_meta_reward(task_reward, cooperation_events, conflict_events, alpha=0.35, beta=0.45):
    r_coop = sum(cooperation_events) * 3.0
    r_conflict = sum(conflict_events) * -8.0
    return task_reward + alpha * r_coop + beta * r_conflict

class CorridorCoordinator:
    def __init__(self):
        self.yield_count = 0
        self.deadlock_count = 0

    def coordinate(self, agents):
        positions = [tuple(a["position"]) for a in agents]
        if len(set(positions)) < len(positions):
            self.deadlock_count += 1
            agents[0]["wait"] = True
            self.yield_count += 1
        return agents
