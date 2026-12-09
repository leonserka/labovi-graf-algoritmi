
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


def odd_vertices(graph):
    rezultat = []

    for v in graph:
        if len(graph[v]) % 2 != 0:
            rezultat.append(v)

    return sorted(rezultat)


def has_euler_tour(graph):
    if len(odd_vertices(graph)) == 0:
        return True
    else:
        return False


def has_euler_trail(graph):
    if len(odd_vertices(graph)) == 0 or len(odd_vertices(graph)) == 2:
        return True
    else:
        return False


def main():
    graph = read_multigraph("kucica.txt")

    print("Neparni vrhovi:", odd_vertices(graph))
    print("Eulerova tura:", has_euler_tour(graph))
    print("Eulerova staza:", has_euler_trail(graph))


if __name__ == "__main__":
    main()
