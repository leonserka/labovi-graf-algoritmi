def bellman_ford(graph, start):
    dist = {v: float("inf") for v in graph}
    dist[start] = 0
    passes = 0

    for i in range(len(graph) - 1):
        changed = False  
        passes += 1
        for u in graph:
            for v in graph[u]:
                if dist[u] + graph[u][v] < dist[v]:
                    dist[v] = dist[u] + graph[u][v]
                    changed = True
        if not changed: 
            break

    for u in graph:
        for v in graph[u]:
            if dist[u] + graph[u][v] < dist[v]:
                return None
    return dist, passes


def main():
    g1 = {'A': {'B': 3, 'E': 10}, 'B': {'C': 1}, 'C': {'D': 2}, 'D': {'E': 1}, 'E': {}}
    g2 = {'E': {}, 'D': {'E': 1}, 'C': {'D': 2}, 'B': {'C': 1}, 'A': {'B': 3, 'E': 10}}
    g3 = {'A': {'B': 2}, 'B': {'C': 1}, 'C': {'A': -4, 'D': 3}, 'D': {}}
    for name, graph in [("g1", g1), ("g2", g2), ("g3", g3)]:
        print(name, bellman_ford(graph, "A"))


if __name__ == "__main__":
    main()
