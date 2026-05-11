import numpy as np


def load_edge_list(path, node_count=None, one_based=True):
    """
    Load a directed graph from a simple edge-list text file.

    Each non-empty, non-comment line must contain two integers:
    source target
    """
    edges = []
    max_index = -1

    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            parts = line.split()
            if len(parts) < 2:
                continue
            i = int(parts[0])
            j = int(parts[1])
            if one_based:
                i -= 1
                j -= 1
            edges.append((i, j))
            if i > max_index:
                max_index = i
            if j > max_index:
                max_index = j

    if node_count is None:
        node_count = max_index + 1

    out_links = [[] for _ in range(node_count)]
    for i, j in edges:
        if 0 <= i < node_count and 0 <= j < node_count:
            out_links[i].append(j)

    return out_links


def build_in_degrees(out_links):
    n = len(out_links)
    indeg = np.zeros(n, dtype=int)
    for i in range(n):
        for j in out_links[i]:
            indeg[j] += 1
    return indeg


def pagerank(out_links, alpha=0.85, eps=1e-8, max_iter=200):
    """
    Power-iteration PageRank on a graph given as adjacency lists of outgoing links.
    Nodes are indexed from 0 to n-1.
    """
    n = len(out_links)
    if n == 0:
        return np.array([], dtype=float), 0

    outdeg = np.array([len(neigh) for neigh in out_links], dtype=float)
    x = np.full(n, 1.0 / n, dtype=float)

    teleport = (1.0 - alpha) / n

    for k in range(max_iter):
        new_x = np.zeros(n, dtype=float)
        dangling_mass = 0.0

        for i in range(n):
            if outdeg[i] > 0:
                contrib = x[i] / outdeg[i]
                for j in out_links[i]:
                    new_x[j] += alpha * contrib
            else:
                dangling_mass += x[i]

        if dangling_mass != 0.0:
            new_x += alpha * dangling_mass / n

        new_x += teleport

        # normalisation
        s = new_x.sum()
        if s > 0.0:
            new_x /= s

        diff = np.abs(new_x - x).sum()
        x = new_x

        if diff < eps:
            return x, k + 1

    return x, max_iter


def choose_targets(pr_vector, indeg, low_quantile=0.1):
    """
    Choose three target nodes: high, medium, low.
    """
    n = len(pr_vector)
    if n == 0:
        raise ValueError("Empty PageRank vector")

    order = np.argsort(-pr_vector)

    high = int(order[0])
    medium = int(order[n // 2])

    # low: among nodes with some in-degree, near the bottom
    low_candidates = [i for i in order[::-1] if indeg[i] > 0]
    if not low_candidates:
        low = int(order[-1])
    else:
        idx = int(len(low_candidates) * low_quantile)
        if idx >= len(low_candidates):
            idx = len(low_candidates) - 1
        low = int(low_candidates[idx])

    return high, medium, low

