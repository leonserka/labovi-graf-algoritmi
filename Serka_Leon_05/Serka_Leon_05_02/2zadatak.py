from collections import deque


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


def bfs(graph, start):
    dist = {start: 0}
    q = deque([start])

    while q:
        u = q.popleft()

        for v in sorted(graph[u]):
            if v not in dist:
                dist[v] = dist[u] + 1
                q.append(v)

    return dist


def levels(dist):
    rezultat = []

    for k in range(max(dist.values()) + 1):
        razina = []

        for v in dist:
            if dist[v] == k:
                razina.append(v)

        rezultat.append(sorted(razina))

    return rezultat


def bfs_parent(graph, start):
    parent = {start: None}
    q = deque([start])

    while q:
        u = q.popleft()

        for v in sorted(graph[u]):
            if v not in parent:
                parent[v] = u
                q.append(v)

    return parent


def path(parent, t):
    if t not in parent:
        return []

    p = []

    while t is not None:
        p.append(t)
        t = parent[t]

    p.reverse()
    return p


def eccentricity(graph, v):
    dist = bfs(graph, v)

    if len(dist) != len(graph):
        return None

    return max(dist.values())


def diameter(graph):
    d = 0

    for v in graph:
        e = eccentricity(graph, v)

        if e is None:
            return None

        if e > d:
            d = e

    return d

def main():
    graph = read_graph("graf.txt")
    start = 4
    cilj = 12
    dist = bfs(graph, start)
    print("Udaljenosti:", dist)
    print("Razine:", levels(dist))
    parent = bfs_parent(graph, start)
    print("Prethodnici:", parent)
    print("Najkraci put:", path(parent, cilj))
    print("Ekscentricitet:", eccentricity(graph, start))
    print("Dijametar:", diameter(graph))

if __name__ == "__main__":
    main()
