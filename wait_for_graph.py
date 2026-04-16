class WaitForGraph:

    def __init__(self, process_ids):
        self.adj = {pid: [] for pid in process_ids}
        self.process_ids = list(process_ids)

    def add_edge(self, f, t):
        if f == t:
            return "Self wait not allowed"
        if t in self.adj[f]:
            return "Edge already exists"
        self.adj[f].append(t)
        return f"Edge added {f}->{t}"

    def remove_edge(self, f, t):
        if t not in self.adj[f]:
            return "No such edge"
        self.adj[f].remove(t)
        return f"Edge removed {f}->{t}"

    def clear_all_edges(self):
        for p in self.process_ids:
            self.adj[p] = []

    def get_edges(self):
        return [(s, t) for s in self.adj for t in self.adj[s]]

    def neighbors(self, pid):
        return self.adj[pid]