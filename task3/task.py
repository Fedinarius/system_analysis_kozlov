import json
import numpy as np


def compare_clusters(C, cluster_p, cluster_q):
    s_pq = 0
    s_qp = 0
    for i in cluster_p:
        for j in cluster_q:
            if C[i - 1, j - 1]:
                s_pq += 1
            if C[j - 1, i - 1]:
                s_qp += 1
    return s_pq - s_qp


def order_clusters(C, clusters):
    ordered = clusters[:]
    changed = True
    while changed:
        changed = False
        for i in range(len(ordered) - 1):
            a, b = ordered[i], ordered[i + 1]
            if compare_clusters(C, a, b) < 0:
                ordered[i], ordered[i + 1] = ordered[i + 1], ordered[i]
                changed = True
    return ordered


def warshall(A: np.ndarray) -> np.ndarray:
    n = A.shape[0]
    R = A.copy().astype(bool)
    for k in range(n):
        for i in range(n):
            for j in range(n):
                R[i, j] = R[i, j] or (R[i, k] and R[k, j])
    return R


def connected_components(E_star: np.ndarray):
    n = E_star.shape[0]
    visited = [False] * n
    clusters = []
    for v in range(n):
        if visited[v]:
            continue
        stack = [v]
        visited[v] = True
        comp = []
        while stack:
            u = stack.pop()
            comp.append(u + 1)
            for w in range(n):
                if E_star[u, w] and not visited[w]:
                    visited[w] = True
                    stack.append(w)
        clusters.append(sorted(comp))
    return clusters


def ranking_to_Y(ranking):
    elems = set()
    for level in ranking:
        if isinstance(level, int):
            elems.add(level)
        else:
            elems.update(level)
    n = max(elems)

    pos = {}
    for layer, level in enumerate(ranking):
        if isinstance(level, int):
            pos[level] = layer
        else:
            for x in level:
                pos[x] = layer

    Y = np.zeros((n, n), dtype=bool)
    for a in range(1, n + 1):
        for b in range(1, n + 1):
            if pos[a] <= pos[b]:
                Y[a - 1, b - 1] = True
    return Y


def strict_pref(Y):
    return np.logical_and(Y, np.logical_not(Y.T))


def main(json_a: str, json_b: str) -> str:
    A = json.loads(json_a)
    B = json.loads(json_b)

    YA = ranking_to_Y(A)
    YB = ranking_to_Y(B)
    SA = strict_pref(YA)
    SB = strict_pref(YB)

    CONFLICT = np.logical_or(np.logical_and(SA, SB.T),
                             np.logical_and(SA.T, SB))

    n = CONFLICT.shape[0]
    core = []
    for i in range(n):
        for j in range(i + 1, n):
            if CONFLICT[i, j]:
                core.append([i + 1, j + 1])

    C = np.logical_and(YA, YB)
    for i, j in core:
        C[i - 1, j - 1] = True
        C[j - 1, i - 1] = True

    E = np.logical_and(C, C.T)
    E_star = warshall(E)

    clusters = connected_components(E_star)
    ordered_clusters = order_clusters(C, clusters)

    ranking = []
    for cl in ordered_clusters:
        if len(cl) == 1:
            ranking.append(cl[0])
        else:
            ranking.append(cl)

    return json.dumps([core, ranking], ensure_ascii=False)
