import time


def measure(f, *args, repeat=3):
    best = float('inf')
    for _ in range(repeat):
        start = time.perf_counter()
        f(*args)
        best = min(best, time.perf_counter() - start)
    return best
