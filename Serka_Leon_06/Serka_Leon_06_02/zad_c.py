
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


def nearest_neighbour(graph, start):
    unvisited = set(graph)
    unvisited.remove(start)

    tour = [start]
    current = start

    while unvisited:
        nearest = min(
            sorted(unvisited),
            key=lambda v: graph[current][v]
        )

        tour.append(nearest)
        unvisited.remove(nearest)
        current = nearest

    tour.append(start)

    return tour


def main():
    graph = read_weighted("gradovi.txt")

    for start in graph:
        tour = nearest_neighbour(graph, start)

        print("Pocetni grad:", start)
        print("Tura:", tour)
        print("Duljina:", tour_length(graph, tour))
        print()

    best = brute_force(graph)

    print("Brute force:", best)
    print("Najkraca duljina:",
          tour_length(graph, best))


if __name__ == "__main__":
    main()
