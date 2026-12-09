
from itertools import permutations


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


def tour_length(graph, tour):
    duljina = 0

    for i in range(len(tour) - 1):
        u = tour[i]
        v = tour[i + 1]

        duljina += graph[u][v]

    return duljina


def brute_force(graph):
    cities = list(graph)
    first = cities[0]

    best = None
    best_len = None

    for p in permutations(cities[1:]):
        tour = [first] + list(p) + [first]
        length = tour_length(graph, tour)

        if best is None or length < best_len:
            best = tour
            best_len = length

    return best


def main():
    graph = read_weighted("gradovi.txt")

    tour = brute_force(graph)

    print("Najkraca tura:", tour)
    print("Duljina:", tour_length(graph, tour))


if __name__ == "__main__":
    main()
