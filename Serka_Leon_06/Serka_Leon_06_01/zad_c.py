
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


def hierholzer(graph, start):
    g = {u: list(graph[u]) for u in graph}
    stack = [start]
    result = []

    while stack:
        u = stack[-1]

        if g[u]:
            v = g[u].pop()
            g[v].remove(u)
            stack.append(v)
        else:
            result.append(stack.pop())

    return result[::-1]


def main():
    graph = read_multigraph("leptir.txt")
    start = 1

    walk = hierholzer(graph, start)

    print("Eulerova tura:", walk)

if __name__ == "__main__":
    main()
