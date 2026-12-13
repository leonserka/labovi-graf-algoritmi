from pathlib import Path
import math
from Serka_Leon_08_03 import bellman_ford


def read_rates(filename):
    graph = {}
    with open(filename, encoding="utf-8") as f:
        n, m = map(int, f.readline().split())
        for line in f:
            if line.strip():
                u, v, rate = line.split()
                graph.setdefault(u, {})[v] = -math.log(float(rate))
                graph.setdefault(v, {})
    return graph


def arbitrage(graph):
    for start in graph:
        if bellman_ford(graph, start) is None:
            return True
    return False


def main():
    folder = Path(__file__).parent / "datoteke"
    for name in ["tecajevi.txt", "tecajevi_ok.txt"]:
        graph = read_rates(folder / name)
        print(name, "- arbitraza:", arbitrage(graph))

    graph = read_rates(folder / "tecajevi.txt")
    cycle = ["EUR", "GBP", "CHF", "EUR"]
    product = 1
    for u, v in zip(cycle, cycle[1:]):
        product *= math.exp(-graph[u][v])
    print("Umnozak:", round(product, 5))
    print("Od 1000 EUR dobijemo:", round(1000 * product, 2), "EUR")


if __name__ == "__main__":
    main()
