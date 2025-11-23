import matplotlib.pyplot as plt
import networkx as nx


class MetroNetwork:
    """Kharkiv Metro Network Model"""

    # Line definitions
    RED_LINE = [
        "Kholodna Hora", "Vokzalna", "Tsentralnyi Rynok",
        "Maidan Konstytutsii", "Levada", "Sportyvna",
        "Zavodska", "Turboatom", "Palats Sportu",
        "Armiiska", "Imeni O.S. Maselskoho", "Traktornyi Zavod", "Industrialna"
    ]

    BLUE_LINE = [
        "Istorychnyi Muzei", "Universytet", "Yaroslava Mudroho",
        "Kyivska", "Akademika Barabashova", "Akademika Pavlova",
        "Studentska", "Saltivska"
    ]

    GREEN_LINE = [
        "Metrobudivnykiv", "Zakhysnykiv Ukrainy", "Arkhitektora Beketova",
        "Derzhprom", "Naukova", "Botanichnyi Sad",
        "23 Serpnia", "Oleksiivska", "Peremoha"
    ]

    TRANSFERS = [
        ("Maidan Konstytutsii", "Istorychnyi Muzei"),
        ("Derzhprom", "Universytet"),
        ("Sportyvna", "Metrobudivnykiv"),
    ]

    def __init__(self):
        self.graph = nx.Graph()
        self._build_network()

    def _build_network(self) -> None:
        for line in [self.RED_LINE, self.BLUE_LINE, self.GREEN_LINE]:
            for i in range(len(line) - 1):
                self.graph.add_edge(line[i], line[i + 1])

        for station1, station2 in self.TRANSFERS:
            self.graph.add_edge(station1, station2)

    def analyze(self) -> dict:
        stats = {
            "nodes": self.graph.number_of_nodes(),
            "edges": self.graph.number_of_edges(),
            "avg_degree": sum(dict(self.graph.degree()).values()) / self.graph.number_of_nodes(),
            "density": nx.density(self.graph),
            "is_connected": nx.is_connected(self.graph),
        }

        degrees = dict(self.graph.degree())
        stats["max_degree_station"] = max(degrees, key=degrees.get)
        stats["max_degree"] = degrees[stats["max_degree_station"]]

        return stats

    def _get_positions(self) -> dict:
        pos = {}

        # Red Line - horizontal with bend
        for i, station in enumerate(self.RED_LINE[:6]):
            pos[station] = (i * 1.2, 0)
        for i, station in enumerate(self.RED_LINE[6:]):
            pos[station] = (6 + i * 1.2, -i * 0.3)

        pos["Istorychnyi Muzei"] = (3.6, 0.4)
        pos["Universytet"] = (4.0, 1.0)
        for i, station in enumerate(self.BLUE_LINE[2:]):
            pos[station] = (4.6 + i * 0.9, 1.8 + i * 0.7)

        pos["Metrobudivnykiv"] = (6.2, 0.6)
        pos["Zakhysnykiv Ukrainy"] = (5.6, 0.9)
        pos["Arkhitektora Beketova"] = (5.3, 1.3)
        pos["Derzhprom"] = (4.4, 1.4)
        for i, station in enumerate(self.GREEN_LINE[4:]):
            pos[station] = (3.8 - i * 0.4, 2.0 + i * 0.7)

        return pos

    def _get_edge_colors(self) -> list:
        colors = []
        red_edges = set(zip(self.RED_LINE[:-1], self.RED_LINE[1:]))
        blue_edges = set(zip(self.BLUE_LINE[:-1], self.BLUE_LINE[1:]))
        green_edges = set(zip(self.GREEN_LINE[:-1], self.GREEN_LINE[1:]))

        for u, v in self.graph.edges():
            if (u, v) in red_edges or (v, u) in red_edges:
                colors.append("#E53935")  # Red
            elif (u, v) in blue_edges or (v, u) in blue_edges:
                colors.append("#1E88E5")  # Blue
            elif (u, v) in green_edges or (v, u) in green_edges:
                colors.append("#43A047")  # Green
            else:
                colors.append("#757575")  # Gray for transfers

        return colors

    def _get_node_colors(self) -> list:
        transfer_stations = {s for pair in self.TRANSFERS for s in pair}
        colors = []

        for node in self.graph.nodes():
            if node in transfer_stations:
                colors.append("white")
            elif node in self.RED_LINE:
                colors.append("#FFCDD2")
            elif node in self.BLUE_LINE:
                colors.append("#BBDEFB")
            else:
                colors.append("#C8E6C9")

        return colors

    def visualize(self, save_path: str = None) -> None:
        plt.figure(figsize=(18, 10))
        plt.title("Kharkiv Metro Network", fontsize=16, fontweight="bold")

        pos = self._get_positions()
        edge_colors = self._get_edge_colors()
        node_colors = self._get_node_colors()

        # Draw edges (lines)
        nx.draw_networkx_edges(
            self.graph, pos, width=4, edge_color=edge_colors, alpha=0.9
        )

        # Draw nodes (stations)
        nx.draw_networkx_nodes(
            self.graph, pos, node_size=600, node_color=node_colors,
            edgecolors="black", linewidths=1.5
        )

        # Draw labels
        nx.draw_networkx_labels(self.graph, pos, font_size=6, font_weight="bold")

        # Legend
        from matplotlib.lines import Line2D
        legend_elements = [
            Line2D([0], [0], color="#E53935", linewidth=4, label="Red (Kholodnohirsko-Zavodska)"),
            Line2D([0], [0], color="#1E88E5", linewidth=4, label="Blue (Saltivska)"),
            Line2D([0], [0], color="#43A047", linewidth=4, label="Green (Oleksiivska)"),
            Line2D([0], [0], color="#757575", linewidth=4, linestyle="--", label="Transfer"),
        ]
        plt.legend(handles=legend_elements, loc="upper left", fontsize=10)

        plt.axis("off")
        plt.tight_layout()

        if save_path:
            plt.savefig(save_path, dpi=150, bbox_inches="tight")
        plt.show()


if __name__ == "__main__":
    metro = MetroNetwork()

    print("Kharkiv Metro Network Analysis")
    print("")

    stats = metro.analyze()
    print(f"\nNodes (stations): {stats['nodes']}")
    print(f"Edges (connections): {stats['edges']}")
    print(f"Average degree: {stats['avg_degree']:.2f}")
    print(f"Graph density: {stats['density']:.4f}")
    print(f"Is connected: {stats['is_connected']}")
    print(f"Station with most connections: {stats['max_degree_station']} ({stats['max_degree']} connections)")

    print("\nDegree of each station:")
    for station, degree in sorted(metro.graph.degree(), key=lambda x: x[1], reverse=True):
        print(f"  {station}: {degree}")

    metro.visualize()
