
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


def dfs_order(graph, start):
    visited = set()
    order = []

    def dfs(u):
        visited.add(u)
        order.append(u)

        for v in sorted(graph[u]):
            if v not in visited:
                dfs(v)

    dfs(start)
    return order


def dfs_stack(graph, start):
    visited = set()
    stack = [start]

    while stack:
        u = stack.pop()

        if u not in visited:
            visited.add(u)

            for v in sorted(graph[u], reverse=True):
                if v not in visited:
                    stack.append(v)

    return visited


def main():
    graph = read_graph("graf.txt")
    start = 4
    print(dfs_order(graph, start))
    print(sorted(dfs_stack(graph, start)))

    lanac = read_graph("lanac.txt")
    try:
        print("Rekurzivni DFS:")
        print(len(dfs_order(lanac, 1)))
    except RecursionError as e:
        print(e)
    print("Iterativni DFS:")
    print(len(dfs_stack(lanac, 1)))


if __name__ == "__main__":
    main()
