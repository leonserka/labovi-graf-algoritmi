
from collections import Counter


def read_multigraph(filename):
    with open(filename) as f:
        n, m = map(int, f.readline().split())
        graph = {}

        for i in range(1, n + 1):
            graph[i] = []

        for line in f:
            if line.strip():
                u, v = map(int, line.split())
                graph[u].append(v)
                graph[v].append(u)

    return graph


def is_euler_trail(graph, walk):
    if not walk:
        return False

    for v in walk:
        if v not in graph:
            return False

    edges = Counter()

    for u in graph:
        for v in graph[u]:
            edge = (min(u, v), max(u, v))
            edges[edge] += 1

    for edge in edges:
        edges[edge] //= 2

    for i in range(len(walk) - 1):
        u = walk[i]
        v = walk[i + 1]

        edge = (min(u, v), max(u, v))

        if edges[edge] == 0:
            return False

        edges[edge] -= 1

    for edge in edges:
        if edges[edge] != 0:
            return False

    return True


def main():
    graph = read_multigraph("kucica.txt")
    walk = [1, 2, 3, 4, 1, 3, 5, 4]

    print("Eulerova staza:", is_euler_trail(graph, walk))


if __name__ == "__main__":
    main()
