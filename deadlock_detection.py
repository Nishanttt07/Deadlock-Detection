from constants import WHITE, GRAY, BLACK
import random

def detect_deadlocks(wfg):

    color = {p: WHITE for p in wfg.process_ids}
    cycles = []
    involved = set()

    def dfs(node, stack):
        color[node] = GRAY
        stack.append(node)

        for n in wfg.neighbors(node):
            if color[n] == GRAY:
                cycle = stack[stack.index(n):] + [n]
                cycles.append(cycle)
                involved.update(cycle)
            elif color[n] == WHITE:
                dfs(n, stack)

        stack.pop()
        color[node] = BLACK

    for p in wfg.process_ids:
        if color[p] == WHITE:
            dfs(p, [])

    return {
        "deadlock_found": len(cycles) > 0,
        "cycles": cycles,
        "involved": involved
    }


def random_edges(pids, k=5):
    edges = set()
    while len(edges) < k:
        a, b = random.sample(pids, 2)
        edges.add((a, b))
    return list(edges)