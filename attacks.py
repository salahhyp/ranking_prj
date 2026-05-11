def add_complete_attack(out_links, target, m):
    """
    Add m attacker nodes forming a complete directed graph,
    all of them pointing to the target.
    """
    n = len(out_links)
    new_out = [list(neigh) for neigh in out_links]

    attacker_indices = list(range(n, n + m))
    for _ in attacker_indices:
        new_out.append([])

    for i in attacker_indices:
        for j in attacker_indices:
            if i != j:
                new_out[i].append(j)
        new_out[i].append(target)

    return new_out, attacker_indices


def add_ring_attack(out_links, target, m):
    """
    Add m attacker nodes that, together with the target,
    form a directed ring of length m + 1.
    """
    n = len(out_links)
    new_out = [list(neigh) for neigh in out_links]

    attacker_indices = list(range(n, n + m))
    for _ in attacker_indices:
        new_out.append([])

    if m == 0:
        return new_out, attacker_indices

    first_attacker = attacker_indices[0]
    new_out[target].append(first_attacker)

    for i in range(m - 1):
        a = attacker_indices[i]
        b = attacker_indices[i + 1]
        new_out[a].append(b)

    last_attacker = attacker_indices[-1]
    new_out[last_attacker].append(target)

    return new_out, attacker_indices


def add_isolated_attack(out_links, target, m):
    """
    Add m attacker nodes that only point to the target.
    """
    n = len(out_links)
    new_out = [list(neigh) for neigh in out_links]

    attacker_indices = list(range(n, n + m))
    for i in attacker_indices:
        new_out.append([target])

    return new_out, attacker_indices

