import numpy as np
import matplotlib.pyplot as plt

from pagerank import load_edge_list, pagerank, build_in_degrees, choose_targets
from attacks import add_complete_attack, add_ring_attack, add_isolated_attack


def node_rank(x, i):
    order = np.argsort(-x)
    pos = int(np.where(order == i)[0][0])
    return pos + 1


def is_effective(old_score, new_score, factor=2.0):
    if old_score == 0.0:
        return new_score > 0.0
    return new_score >= factor * old_score


def run_attacks_for_target(out_links, target, sizes, alpha=0.85, eps=1e-8, max_iter=200):
    base_pr, _ = pagerank(out_links, alpha=alpha, eps=eps, max_iter=max_iter)
    base_score = float(base_pr[target])
    base_rank = node_rank(base_pr, target)

    results = {
        "size": [],
        "type": [],
        "score": [],
        "gain": [],
        "rank_change": [],
        "effective": [],
    }

    for m in sizes:
        for attack_type in ("complete", "ring", "isolated"):
            if attack_type == "complete":
                new_out, _ = add_complete_attack(out_links, target, m)
            elif attack_type == "ring":
                new_out, _ = add_ring_attack(out_links, target, m)
            else:
                new_out, _ = add_isolated_attack(out_links, target, m)

            pr, _ = pagerank(new_out, alpha=alpha, eps=eps, max_iter=max_iter)
            new_score = float(pr[target])
            gain = new_score / base_score if base_score > 0 else 0.0
            new_rank = node_rank(pr, target)
            rank_change = base_rank - new_rank
            eff = is_effective(base_score, new_score)

            results["size"].append(m)
            results["type"].append(attack_type)
            results["score"].append(new_score)
            results["gain"].append(gain)
            results["rank_change"].append(rank_change)
            results["effective"].append(eff)

    return results, base_score, base_rank


def plot_gain_vs_size(results, target_label, graph_label):
    sizes = sorted(set(results["size"]))
    attack_types = sorted(set(results["type"]))

    plt.figure()
    for attack_type in attack_types:
        y = []
        for m in sizes:
            vals = [
                g
                for s, t, g in zip(
                    results["size"], results["type"], results["gain"]
                )
                if s == m and t == attack_type
            ]
            if vals:
                y.append(np.mean(vals))
            else:
                y.append(0.0)
        plt.plot(sizes, y, marker="o", label=attack_type)

    plt.xlabel("Number of attackers")
    plt.ylabel("Relative gain on PageRank")
    plt.title(f"Target {target_label} on {graph_label}")
    plt.legend()
    plt.grid(True, linestyle="--", linewidth=0.5)


def main():
    # Change this path to point to one of the matrices from e-campus.
    path = "data/graph.txt"
    alpha = 0.85
    sizes = [1, 5, 10, 20, 50, 100]

    out_links = load_edge_list(path)

    base_pr, _ = pagerank(out_links, alpha=alpha)
    indeg = build_in_degrees(out_links)
    high, medium, low = choose_targets(base_pr, indeg)

    targets = [
        ("high", high),
        ("medium", medium),
        ("low", low),
    ]

    for label, t in targets:
        res, base_score, base_rank = run_attacks_for_target(
            out_links, t, sizes, alpha=alpha
        )
        print(
            f"Target type {label}, index {t}, base score {base_score:.4e}, "
            f"base rank {base_rank}"
        )
        for m, typ, gain, dr, eff in zip(
            res["size"],
            res["type"],
            res["gain"],
            res["rank_change"],
            res["effective"],
        ):
            print(
                f"  m={m:3d}, {typ:9s}, gain={gain:.3f}, "
                f"rank_change={dr:4d}, effective={eff}"
            )
        plot_gain_vs_size(res, label, "graph.txt")

    plt.show()


if __name__ == "__main__":
    main()

