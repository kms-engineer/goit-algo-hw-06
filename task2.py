import networkx as nx

from task1 import MetroNetwork


class GraphTraversal:

    def __init__(self, graph: nx.Graph):
        self.graph = graph

    def dfs(self, start: str, goal: str) -> list[str] | None:
        try:
            # Get DFS tree edges and build path
            predecessors = dict(nx.dfs_predecessors(self.graph, start))

            if goal not in predecessors and goal != start:
                return None

            # Reconstruct path
            path = [goal]
            current = goal
            while current != start:
                current = predecessors[current]
                path.append(current)
            path.reverse()
            return path
        except nx.NetworkXError:
            return None

    def bfs(self, start: str, goal: str) -> list[str] | None:
        try:
            return nx.shortest_path(self.graph, start, goal)
        except nx.NetworkXNoPath:
            return None


if __name__ == "__main__":
    metro = MetroNetwork()
    traversal = GraphTraversal(metro.graph)

    test_cases = [
        ("Kholodna Hora", "Industrialna"),
        ("Saltivska", "Istorychnyi Muzei"),
        ("Metrobudivnykiv", "Peremoha"),
        ("Kholodna Hora", "Saltivska"),
        ("Industrialna", "Peremoha"),
    ]

    print("DFS vs BFS Path Comparison (using networkx)")
    print("")

    for start, goal in test_cases:
        print(f"\n{start} -> {goal}")
        print("-" * 70)

        dfs_path = traversal.dfs(start, goal)
        bfs_path = traversal.bfs(start, goal)

        print(f"DFS path ({len(dfs_path)} stations): {' -> '.join(dfs_path)}")
        print(f"BFS path ({len(bfs_path)} stations): {' -> '.join(bfs_path)}")

        if len(dfs_path) != len(bfs_path):
            print(f"Difference: BFS is {len(dfs_path) - len(bfs_path)} stations shorter")
