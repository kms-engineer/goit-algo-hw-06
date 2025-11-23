# Algorithms Homework 06 - Graph Algorithms

## Task 1: Graph Model

**Model**: Kharkiv Metro Network

![Kharkiv Metro Network](metro_graph.png)

### Graph Characteristics

| Metric | Value |
|--------|-------|
| Nodes (stations) | 30 |
| Edges (connections) | 30 |
| Average degree | 2.00 |
| Graph density | 0.069 |
| Connected | Yes |

### Metro Lines

| Line | Color | Stations |
|------|-------|----------|
| Kholodnohirsko-Zavodska | Red | 13 |
| Saltivska | Blue | 8 |
| Oleksiivska | Green | 9 |

### Transfer Stations (degree = 3)

- Maidan Konstytutsii — Istorychnyi Muzei (Red-Blue)
- Derzhprom — Universytet (Green-Blue)
- Sportyvna — Metrobudivnykiv (Red-Green)

---

## Task 2: DFS vs BFS Comparison

Using `networkx` built-in functions: `nx.dfs_predecessors()` and `nx.shortest_path()`.

### Results

| Route | DFS | BFS | Difference |
|-------|-----|-----|------------|
| Kholodna Hora -> Industrialna | 13 | 13 | Same |
| Saltivska -> Istorychnyi Muzei | 8 | 8 | Same |
| Metrobudivnykiv -> Peremoha | 9 | 9 | Same |
| Kholodna Hora -> Saltivska | 17 | 12 | BFS -5 |
| Industrialna -> Peremoha | 18 | 17 | BFS -1 |

### Conclusions

1. **BFS guarantees shortest path** (by number of edges)
2. **DFS may find longer path** - explores depth first, takes detours through transfers
3. **Why DFS takes detours**: Uses stack (LIFO), goes deep into one branch before backtracking
4. **Equal paths** occur when there's only one route (no alternative via transfers)

---

## Task 3: Dijkstra's Algorithm

### Shortest Paths by Travel Time

| Route | Time | Stations |
|-------|------|----------|
| Kholodna Hora -> Industrialna | 29 min | 13 |
| Saltivska -> Istorychnyi Muzei | 17 min | 8 |
| Metrobudivnykiv -> Peremoha | 19 min | 9 |
| Kholodna Hora -> Saltivska | 29 min | 12 |
| Industrialna -> Peremoha | 41 min | 17 |

### From Maidan Konstytutsii (Central Station)

| Station | Time | Stations |
|---------|------|----------|
| Tsentralnyi Rynok | 2 min | 2 |
| Levada | 3 min | 2 |
| Vokzalna | 4 min | 3 |
| Istorychnyi Muzei | 5 min | 2 |
| Sportyvna | 5 min | 3 |

### Conclusions

1. **Dijkstra considers weights** - finds path with minimum total travel time
2. **Transfer penalty**: Walking between lines adds 5 min
3. **BFS vs Dijkstra**: BFS finds fewest stations, Dijkstra finds fastest route

---

## Usage

```bash
python task1.py  # Graph analysis + visualization
python task2.py  # DFS vs BFS comparison
python task3.py  # Dijkstra shortest paths
```
