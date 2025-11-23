import heapq

import networkx as nx

from task1 import MetroNetwork


class WeightedMetroNetwork(MetroNetwork):

    def __init__(self):
        super().__init__()
        self._add_weights()

    def _add_weights(self) -> None:
        # Average travel time between stations (minutes)
        weights = {
            # Red Line (Kholodnohirsko-Zavodska)
            ("Kholodna Hora", "Vokzalna"): 3,
            ("Vokzalna", "Tsentralnyi Rynok"): 2,
            ("Tsentralnyi Rynok", "Maidan Konstytutsii"): 2,
            ("Maidan Konstytutsii", "Levada"): 3,
            ("Levada", "Sportyvna"): 2,
            ("Sportyvna", "Zavodska"): 3,
            ("Zavodska", "Turboatom"): 2,
            ("Turboatom", "Palats Sportu"): 2,
            ("Palats Sportu", "Armiiska"): 3,
            ("Armiiska", "Imeni O.S. Maselskoho"): 2,
            ("Imeni O.S. Maselskoho", "Traktornyi Zavod"): 3,
            ("Traktornyi Zavod", "Industrialna"): 2,
            # Blue Line (Saltivska)
            ("Istorychnyi Muzei", "Universytet"): 2,
            ("Universytet", "Yaroslava Mudroho"): 2,
            ("Yaroslava Mudroho", "Kyivska"): 3,
            ("Kyivska", "Akademika Barabashova"): 2,
            ("Akademika Barabashova", "Akademika Pavlova"): 3,
            ("Akademika Pavlova", "Studentska"): 2,
            ("Studentska", "Saltivska"): 3,
            # Green Line (Oleksiivska)
            ("Metrobudivnykiv", "Zakhysnykiv Ukrainy"): 3,
            ("Zakhysnykiv Ukrainy", "Arkhitektora Beketova"): 2,
            ("Arkhitektora Beketova", "Derzhprom"): 2,
            ("Derzhprom", "Naukova"): 2,
            ("Naukova", "Botanichnyi Sad"): 3,
            ("Botanichnyi Sad", "23 Serpnia"): 2,
            ("23 Serpnia", "Oleksiivska"): 3,
            ("Oleksiivska", "Peremoha"): 2,
            # Transfers (walking time)
            ("Maidan Konstytutsii", "Istorychnyi Muzei"): 5,
            ("Derzhprom", "Universytet"): 5,
            ("Sportyvna", "Metrobudivnykiv"): 5,
        }

        for (u, v), weight in weights.items():
            if self.graph.has_edge(u, v):
                self.graph[u][v]["weight"] = weight


class Dijkstra:

    def __init__(self, graph: nx.Graph):
        self.graph = graph

    def shortest_path(self, start: str, goal: str) -> tuple[list[str], int]:
        distances = {node: float("inf") for node in self.graph.nodes}
        distances[start] = 0
        previous = {node: None for node in self.graph.nodes}

        heap = [(0, start)]
        visited = set()

        while heap:
            current_dist, current = heapq.heappop(heap)

            if current in visited:
                continue
            visited.add(current)

            if current == goal:
                break

            for neighbor in self.graph.neighbors(current):
                if neighbor in visited:
                    continue

                weight = self.graph[current][neighbor].get("weight", 1)
                distance = current_dist + weight

                if distance < distances[neighbor]:
                    distances[neighbor] = distance
                    previous[neighbor] = current
                    heapq.heappush(heap, (distance, neighbor))

        # Reconstruct path
        path = []
        current = goal
        while current is not None:
            path.append(current)
            current = previous[current]
        path.reverse()

        return path, distances[goal]

    def all_shortest_paths(self) -> dict:
        nodes = list(self.graph.nodes)
        results = {}

        for start in nodes:
            results[start] = {}
            for goal in nodes:
                if start != goal:
                    path, distance = self.shortest_path(start, goal)
                    results[start][goal] = {"path": path, "distance": distance}

        return results


if __name__ == "__main__":
    metro = WeightedMetroNetwork()
    dijkstra = Dijkstra(metro.graph)

    test_cases = [
        ("Kholodna Hora", "Industrialna"),
        ("Saltivska", "Istorychnyi Muzei"),
        ("Metrobudivnykiv", "Peremoha"),
        ("Kholodna Hora", "Saltivska"),
        ("Industrialna", "Peremoha"),
    ]

    print("Dijkstra's Algorithm - Shortest Paths (by travel time)")
    print("")

    for start, goal in test_cases:
        path, distance = dijkstra.shortest_path(start, goal)
        print(f"\n{start} -> {goal}")
        print(f"  Time: {distance} minutes")
        print(f"  Path ({len(path)} stations): {' -> '.join(path)}")

    # Show shortest paths from central station
    print("")
    print("Shortest paths from Maidan Konstytutsii to all stations")
    print("")

    all_paths = dijkstra.all_shortest_paths()
    central_paths = all_paths["Maidan Konstytutsii"]

    sorted_paths = sorted(central_paths.items(), key=lambda x: x[1]["distance"])
    for station, data in sorted_paths:
        print(f"  {station}: {data['distance']} min ({len(data['path'])} stations)")
