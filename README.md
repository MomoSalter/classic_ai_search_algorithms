# Search Algorithms in Python

A collection of classic AI search algorithms implemented in Python, covering both uninformed and informed search strategies.

---

## Files Overview

| File | Algorithm | Type |
|------|-----------|------|
| `BreadthFirstSearch.py` | Breadth-First Search (BFS) | Uninformed |
| `dfs.py` | Depth-First Search (DFS) | Uninformed |
| `uniformedcostsearch.py` | Uniform Cost Search (UCS) | Uninformed |
| `Greedy.py` | Greedy Best-First Search | Informed |
| `Astar.py` | A* Search | Informed |

---

## Algorithms

### Breadth-First Search — `BreadthFirstSearch.py`
Explores nodes level by level using a **queue (FIFO)**. Guarantees the shortest path in terms of number of edges.

- **Graph:** Unweighted directed graph
- **Start → Goal:** `A → J`
- **Returns:** The path as a list of node names

---

### Depth-First Search — `dfs.py`
Explores as deep as possible along each branch before backtracking, using a **stack (LIFO)**.

- **Graph:** Unweighted directed graph (same structure as BFS)
- **Start → Goal:** `A → J`
- **Returns:** The path as a list of node names

---

### Uniform Cost Search — `uniformedcostsearch.py`
Expands the lowest-cost path first by sorting the frontier by **cumulative g(n) cost**. Guarantees the optimal (cheapest) path in weighted graphs.

- **Graph:** Weighted directed graph
- **Start → Goal:** `A → J`
- **Returns:** The path as a list of `(node, cost)` tuples

---

### Greedy Best-First Search — `Greedy.py`
Selects the node that appears closest to the goal using a **heuristic h(n)**, without considering the cost already paid to reach it.

- **Graph:** Weighted directed graph with heuristic table
- **Start → Goal:** `S → G`
- **Heuristic:** Pre-defined `H_table` per node
- **Returns:** The path as a list of `(node, cost)` tuples

---

### A* Search — `Astar.py`
Combines the actual path cost **g(n)** and the heuristic estimate **h(n)** into **f(n) = g(n) + h(n)**. Optimal and complete when the heuristic is admissible.

- **Graph:** Weighted directed graph with heuristic table
- **Start → Goal:** `S → G`
- **Heuristic:** Pre-defined `H_table` per node
- **Returns:** The path as a list of `(node, cost)` tuples

---

## How to Run

Each file is self-contained and can be run directly:

```bash
python BreadthFirstSearch.py
python dfs.py
python uniformedcostsearch.py
python Greedy.py
python Astar.py
```

No external dependencies are required — all implementations use the Python standard library only.

---

## Author

**Moaaz Ahmed**
- GitHub: [@Moaaz Ahmed](https://github.com/MoaazSalter)
