import random
import os


def generate_erdos_graph(n, p, path):
    """
    Generate a random directed graph with n nodes.
    For each ordered pair (i, j), i != j, we add an arc with probability p.
    Nodes are numbered from 1 to n in the output file.
    """
    os.makedirs(os.path.dirname(path), exist_ok=True)

    with open(path, "w", encoding="utf-8") as f:
        f.write("# random Erdos-type directed graph\n")
        f.write(f"# n={n}, p={p}\n")
        for i in range(1, n + 1):
            for j in range(1, n + 1):
                if i == j:
                    continue
                if random.random() < p:
                    f.write(f"{i} {j}\n")


def main():
    # You can change these values if needed
    n = 1000   # number of nodes
    p = 0.002  # probability of an edge i->j

    out_path = os.path.join("data", "graph.txt")
    print(f"Generating random graph with n={n}, p={p} into {out_path}...")
    generate_erdos_graph(n, p, out_path)
    print("Done.")


if __name__ == "__main__":
    main()

