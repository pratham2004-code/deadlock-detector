class DeadlockDetector:
    def __init__(self):
        self.wait_for_graph = {}

    def add_edge(self, process, resource):
        if process not in self.wait_for_graph:
            self.wait_for_graph[process] = []
        self.wait_for_graph[process].append(resource)

    def detect_deadlock(self):
        visited = set()
        rec_stack = set()

        def dfs(node):
            if node in rec_stack:
                return True
            if node in visited:
                return False
            visited.add(node)
            rec_stack.add(node)
            for neighbor in self.wait_for_graph.get(node, []):
                if dfs(neighbor):
                    return True
            rec_stack.remove(node)
            return False

        for node in self.wait_for_graph:
            if dfs(node):
                return True
        return False
