from pathlib import Path
from time import perf_counter
from multiprocessing import Process, Queue
import networkx as nx
from Serka_Leon_07_01 import kruskal


def read_graph(filename):
    with open(filename, encoding="utf-8") as f:
        n, m = map(int, f.readline().split())
        graph = {u: {} for u in range(1, n + 1)}
        for line in f:
            if line.strip():
                u, v, w = line.split()
                u, v, w = int(u), int(v), float(w)
                graph[u][v] = w
                graph[v][u] = w
    return graph


def measure(filename, result):
    graph = read_graph(filename)
    start = perf_counter()
    tree = kruskal(graph)
    elapsed = perf_counter() - start
    result.put((elapsed, sum(w for u, v, w in tree)))


def main():
    folder = Path(__file__).parent / "vjezba07-datoteke"
    medium_time = None
    medium_size = None

    for name in ["mst_small.txt", "mst_medium.txt", "mst_large.txt"]:
        filename = folder / name
        graph = read_graph(filename)
        n = len(graph)
        m = sum(len(graph[u]) for u in graph) // 2
        print("\n" + name, "Vrhovi:", n, "Bridovi:", m, flush=True)

        result = Queue()
        process = Process(target=measure, args=(filename, result))
        process.start()
        process.join(120)

        if process.is_alive():
            process.terminate()
            process.join()
            print("Kruskal: prekinut nakon 120 sekundi.", flush=True)
            if medium_time is not None:
                estimate = medium_time * (m * n) / medium_size
                print("Procjena prema O(m*n):", round(estimate, 2), "s", flush=True)
        else:
            if process.exitcode != 0:
                raise RuntimeError("Mjerenje Kruskala nije uspjelo")
            elapsed, weight = result.get()
            print("Kruskal:", round(elapsed, 6), "s; tezina:", weight, flush=True)
            if name == "mst_medium.txt":
                medium_time = elapsed
                medium_size = m * n
        result.close()

        G = nx.Graph()
        G.add_nodes_from(graph)
        for u in graph:
            for v in graph[u]:
                G.add_edge(u, v, weight=graph[u][v])

        start = perf_counter()
        T = nx.minimum_spanning_tree(G)
        elapsed = perf_counter() - start
        print("NetworkX:", round(elapsed, 6), "s; tezina:",
              T.size(weight="weight"), flush=True)


if __name__ == "__main__":
    main()
