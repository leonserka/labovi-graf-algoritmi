from collections import deque


def read_maze(filename):
    with open(filename, encoding="utf-8") as f:
        return [line.rstrip("\r\n") for line in f]


def find(maze, ch):
    for i, row in enumerate(maze):
        for j, value in enumerate(row):
            if value == ch:
                return (i, j)
    return None


def neighbours(maze, cell):
    i, j = cell
    result = []

    for ni, nj in [(i - 1, j), (i + 1, j),
                   (i, j - 1), (i, j + 1)]:
        if 0 <= ni < len(maze):
            if 0 <= nj < len(maze[ni]) and maze[ni][nj] != "#":
                result.append((ni, nj))

    return result


def shortest_path(maze):
    start = find(maze, "S")
    end = find(maze, "E")

    if start is None or end is None:
        return []

    queue = deque([start])
    parent = {start: None}

    while queue:
        cell = queue.popleft()

        if cell == end:
            path = []
            while cell is not None:
                path.append(cell)
                cell = parent[cell]
            return path[::-1]

        for neighbour in neighbours(maze, cell):
            if neighbour not in parent:
                parent[neighbour] = cell
                queue.append(neighbour)

    return []


def draw_path(maze, p):
    result = [list(row) for row in maze]

    for i, j in p:
        if result[i][j] not in ("S", "E"):
            result[i][j] = "*"

    return ["".join(row) for row in result]


def main():
    maze = read_maze("labirint.txt")
    path = shortest_path(maze)

    if path:
        print("Broj koraka:", len(path) - 1)
        for row in draw_path(maze, path):
            print(row)
    else:
        print("Put od S do E ne postoji.")


if __name__ == "__main__":
    main()