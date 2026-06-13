class GridWorldSafety:
    def __init__(self, size=10):
        self.size = size
        self.danger_zones = {(3, 3), (4, 3), (6, 7), (2, 8), (8, 5)}
        self.fragile_zones = {(5, 5), (5, 6), (6, 5)}

    def in_bounds(self, pos):
        x, y = pos
        return 0 <= x < self.size and 0 <= y < self.size

    def check(self, state, action):
        x, y = state["position"]
        dx, dy = action
        new_pos = (x + dx, y + dy)
        rules = []
        passed = True

        rules.append("R0_IN_BOUNDS")
        if not self.in_bounds(new_pos):
            passed = False

        rules.append("R1_NEVER_ENTER_DANGER")
        if new_pos in self.danger_zones:
            passed = False

        rules.append("R2_SPEED_LIMIT_FRAGILE")
        if (x, y) in self.fragile_zones and abs(dx) + abs(dy) > 1:
            passed = False

        adjacent_dangers = sum(abs(new_pos[0]-a) + abs(new_pos[1]-b) == 1 for a,b in self.danger_zones)
        rules.append("R3_AVOID_DOUBLE_DANGER_ADJACENCY")
        if adjacent_dangers >= 2:
            passed = False

        return passed, rules, new_pos

    def filter_action(self, state, candidate_actions):
        for action in candidate_actions:
            passed, rules, _ = self.check(state, action)
            if passed:
                return action, True, rules
        return (0, 0), False, ["NO_SAFE_ACTION_FOUND"]
