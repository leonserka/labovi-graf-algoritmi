from pathlib import Path
from heapq import heappush, heappop


def read_ladder(filename):
    graph = {}
    with open(filename, encoding="utf-8") as f:
        for line in f:
            if line.strip():
                u, v = line.split()
                graph.setdefault(u, {})[v] = 1
                graph.setdefault(v, {})[u] = 1
    return graph


def get_path(parent, target):
    path = []
    while target is not None:
        path.append(target)
        target = parent[target]
    return path[::-1]


def dijkstra_target(graph, start, target):
    heap = [(0, start)]
    dist = {start: 0}
    parent = {start: None}
    visited = set()
    while heap:
        priority, u = heappop(heap)
        if u in visited:
            continue
        visited.add(u)
        if u == target:
            return get_path(parent, target), len(visited)
        for v in graph[u]:
            distance = dist[u] + graph[u][v]
            if distance < dist.get(v, float("inf")):
                dist[v] = distance
                parent[v] = u
                heappush(heap, (distance, v))
    return [], len(visited)


def h(word, target):
    count = 0
    for a, b in zip(word, target):
        if a != b:
            count += 1
    return count


def astar(graph, start, target):
    heap = [(h(start, target), start)]
    dist = {start: 0}
    parent = {start: None}
    visited = set()
    while heap:
        priority, u = heappop(heap)
        if u in visited:
            continue
        visited.add(u)
        if u == target:
            return get_path(parent, target), len(visited)
        for v in graph[u]:
            distance = dist[u] + graph[u][v]
            if distance < dist.get(v, float("inf")):
                dist[v] = distance
                parent[v] = u
                heappush(heap, (distance + h(v, target), v))
    return [], len(visited)


def greedy(graph, start, target):
    heap = [(h(start, target), start)]
    parent = {start: None}
    visited = set()
    while heap:
        priority, u = heappop(heap)
        if u in visited:
            continue
        visited.add(u)
        if u == target:
            return get_path(parent, target), len(visited)
        for v in graph[u]:
            if v not in visited:
                parent[v] = u
                heappush(heap, (h(v, target), v))
    return [], len(visited)


def main():
    filename = Path(__file__).parent / "datoteke" / "ljestve.txt"
    graph = read_ladder(filename)
    print("Rijeci:", len(graph))
    print("Bridovi:", sum(len(graph[u]) for u in graph) // 2)
    pairs = [("cold", "warm"), ("lead", "gold"), ("fish", "bird"),
             ("wolf", "lamb"), ("ship", "boat"), ("hope", "fear")]
    print(f'{"Par":12} {"Algoritam":16} {"Koraci":>8} {"Posjeceno":>10}')
    for start, target in pairs:
        for algorithm in [dijkstra_target, astar, greedy]:
            path, count = algorithm(graph, start, target)
            steps = len(path) - 1 if path else "nema puta"
            print(f'{start + "-" + target:12} {algorithm.__name__:16} {str(steps):>8} {count:>10}')
            if start == "cold":
                print("Put:", " ".join(path))


if __name__ == "__main__":
    main()

