from collections import deque


def read_digraph(filename):
    graph = {}

    with open(filename, encoding="utf-8") as f:
        for line in f:
            if line.strip():
                u, v = line.split()

                if u not in graph:
                    graph[u] = set()
                if v not in graph:
                    graph[v] = set()

                graph[u].add(v)

    return graph


# (a)
def in_degrees(graph):
    degrees = {u: 0 for u in graph}

    for u in graph:
        for v in graph[u]:
            degrees[v] += 1

    return degrees


def sources(graph):
    degrees = in_degrees(graph)
    return sorted(u for u in graph if degrees[u] == 0)


def sinks(graph):
    return sorted(u for u in graph if len(graph[u]) == 0)


# (b)
def is_topological(graph, order):
    if len(order) != len(graph) or set(order) != set(graph):
        return False

    position = {u: i for i, u in enumerate(order)}

    for u in graph:
        for v in graph[u]:
            if position[u] >= position[v]:
                return False

    return True


# (c)
def topo_sort(graph):
    degrees = in_degrees(graph)
    queue = deque(sources(graph))
    order = []

    while queue:
        u = queue.popleft()
        order.append(u)

        for v in sorted(graph[u]):
            degrees[v] -= 1

            if degrees[v] == 0:
                queue.append(v)

    return order


# (d)
def main():
    graph = read_digraph("predmeti.txt")

    print("Izvori:", sources(graph))
    print("Ponori:", sinks(graph))

    for filename in ["predmeti.txt", "predmeti_greska.txt"]:
        graph = read_digraph(filename)
        order = topo_sort(graph)

        print("\nDatoteka:", filename)
        print("Topološki uređaj:", order)
        print("Ispravan:", is_topological(graph, order))
        print("Nedostaju:", sorted(set(graph) - set(order)))


if __name__ == "__main__":
    main()