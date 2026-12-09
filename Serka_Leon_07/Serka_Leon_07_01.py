from pathlib import Path


def read_graph(filename):
    graph = {}
    with open(filename, encoding="utf-8") as f:
        for line in f:
            if line.strip():
                u, v, w = line.split()
                w = float(w)
                graph.setdefault(u, {})[v] = w
                graph.setdefault(v, {})[u] = w
    return graph


def kruskal(graph):
    components = [{u} for u in graph]
    edges = []
    seen = set()
    for u in graph:
        for v, w in graph[u].items():
            edge = frozenset((u, v))
            if edge not in seen:
                edges.append((u, v, w))
                seen.add(edge)
    edges.sort(key=lambda edge: edge[2])
    tree = []
    for u, v, w in edges:
        a = next(c for c in components if u in c)
        b = next(c for c in components if v in c)
        if a is not b:
            tree.append((u, v, w))
            a.update(b)
            components.remove(b)
    return tree


def main():
    filename = Path(__file__).parent / "vjezba07-datoteke" / "mjesta.txt"
    tree = kruskal(read_graph(filename))
    for u, v, w in tree:
        print(u, "-", v, ":", w, "km")
    print("Broj dionica:", len(tree))
    print("Ukupna duljina:", sum(w for u, v, w in tree), "km")


if __name__ == "__main__":
    main()
