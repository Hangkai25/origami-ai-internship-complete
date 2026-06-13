import networkx as nx

class HTDPlanner:
    def __init__(self):
        self.graph = nx.DiGraph()
        self._build_default_graph()

    def _build_default_graph(self):
        edges = [
            ("deliver_medication", "navigate_to_cabinet"),
            ("deliver_medication", "verify_medication"),
            ("deliver_medication", "navigate_to_resident"),
            ("deliver_medication", "confirm_intake"),
            ("navigate_to_cabinet", "plan_path"),
            ("navigate_to_cabinet", "avoid_obstacle"),
            ("verify_medication", "scan_nfc"),
            ("navigate_to_resident", "localize_resident"),
            ("navigate_to_resident", "approach_safely"),
            ("confirm_intake", "observe_confirmation"),
        ]
        self.graph.add_edges_from(edges)

    def plan(self, goal="deliver_medication"):
        return list(nx.dfs_preorder_nodes(self.graph, source=goal))

    def replan_branch(self, failed_node):
        if failed_node not in self.graph:
            return []
        return list(nx.dfs_preorder_nodes(self.graph, source=failed_node))
