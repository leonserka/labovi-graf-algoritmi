from pathlib import Path
from Serka_Leon_07_01 import kruskal


def read_photos(filename):
    photos = {}
    with open(filename, encoding="utf-8") as f:
        for line in f:
            if line.strip():
                photo, day, hour, minute = line.split()
                photos[photo] = (int(day) * 24 + int(hour)) * 60 + int(minute)
    return photos


def photo_graph(photos):
    graph = {}
    for u in photos:
        graph[u] = {}
        for v in photos:
            if u != v:
                graph[u][v] = abs(photos[u] - photos[v]) / 60
    return graph


def components(photos, tree):
    graph = {u: set() for u in photos}
    for u, v, w in tree:
        graph[u].add(v)
        graph[v].add(u)
    visited = set()
    result = []
    for start in photos:
        if start in visited:
            continue
        stack = [start]
        visited.add(start)
        album = []
        while stack:
            u = stack.pop()
            album.append(u)
            for v in graph[u]:
                if v not in visited:
                    visited.add(v)
                    stack.append(v)
        result.append(sorted(album))
    return result


def albums(photos, tree, d):
    edges = []
    for u, v, w in tree:
        if w <= d:
            edges.append((u, v, w))
    return components(photos, edges)


def edges_to_remove(photos, tree, s):
    if s < 1:
        raise ValueError("s mora biti barem 1")
    remaining = sorted(tree, key=lambda edge: edge[2])
    removed = 0
    while any(len(album) > s for album in components(photos, remaining)):
        remaining.pop()
        removed += 1
    return removed


def main():
    filename = Path(__file__).parent / "vjezba07-datoteke" / "fotografije.txt"
    photos = read_photos(filename)
    graph = photo_graph(photos)
    tree = kruskal(graph)
    print("Vrhovi:", len(graph))
    print("Bridovi:", sum(len(graph[u]) for u in graph) // 2)
    for d in [24, 12]:
        result = albums(photos, tree, d)
        print("\nd =", d, "Broj albuma:", len(result))
        for album in result:
            print(len(album), album)
    print("\nZa s = 10 ukloniti:", edges_to_remove(photos, tree, 10))
    degrees = {u: 0 for u in photos}
    for u, v, w in tree:
        degrees[u] += 1
        degrees[v] += 1
    print("\nStupnjevi:")
    for u in sorted(degrees):
        print(u, degrees[u])
    print("Dva vrha imaju stupanj 1, a ostali 2 pa je stablo put.")


if __name__ == "__main__":
    main()

