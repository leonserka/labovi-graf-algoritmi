
def read_graph(filename):
    with open(filename) as f:
        n, m = map(int, f.readline().split())
        graph = {}
        for i in range(1, n + 1):
            graph[i] = set()

        for line in f:
            if line.strip():
                u, v = map(int, line.split())
                graph[u].add(v)
                graph[v].add(u)

    return graph


def is_walk(graph, walk):
    if not walk:
        return False

    for v in walk:
        if v not in graph:
            return False

    for i in range(len(walk) - 1):
        u = walk[i]
        v = walk[i + 1]

        if v not in graph[u]:
            return False

    return True


def is_path(graph, walk):
    return is_walk(graph, walk) and len(walk) == len(set(walk))


def is_cycle(graph, walk):
    return (len(walk) >= 4
            and walk[0] == walk[-1]
            and is_path(graph, walk[:-1])
            and is_walk(graph, walk))


def main():
    graph = read_graph("graf.txt")

    walk = [4, 5, 9, 8]

    print("Graf:", graph)
    print("Setnja:", is_walk(graph, walk))
    print("Put:", is_path(graph, walk))
    print("Ciklus:", is_cycle(graph, walk))


if __name__ == "__main__":
    main()
