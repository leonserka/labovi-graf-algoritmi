
def read_weighted(filename):
    graph = {}

    with open(filename) as f:
        for line in f:
            if line.strip():
                u, v, w = line.split()
                w = int(w)

                if u not in graph:
                    graph[u] = {}

                if v not in graph:
                    graph[v] = {}

                graph[u][v] = w
                graph[v][u] = w

    return graph


def is_hamilton_cycle(graph, tour):
    if len(graph) < 3:
        return False

    if len(tour) != len(graph) + 1:
        return False

    if tour[0] != tour[-1]:
        return False

    if len(set(tour[:-1])) != len(graph):
        return False

    if set(tour[:-1]) != set(graph):
        return False

    for i in range(len(tour) - 1):
        u = tour[i]
        v = tour[i + 1]

        if v not in graph[u]:
            return False

    return True


def tour_length(graph, tour):
    duljina = 0

    for i in range(len(tour) - 1):
        u = tour[i]
        v = tour[i + 1]

        duljina += graph[u][v]

    return duljina


def main():
    graph = read_weighted("gradovi.txt")

    tour = ["Zagreb", "Osijek", "Sisak",
            "Pula", "Dubrovnik", "Koprivnica",
            "Sibenik", "Gospic", "Zagreb"]

    print("Hamiltonov ciklus:",
          is_hamilton_cycle(graph, tour))

    print("Duljina ture:",
          tour_length(graph, tour))


if __name__ == "__main__":
    main()
