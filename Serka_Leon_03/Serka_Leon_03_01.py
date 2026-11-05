

def digit_sum(n):
    if n < 10:
        return n
    return n % 10 + digit_sum(n // 10)


def count(lst, x):
    if len(lst) == 0:
        return 0
    if lst[0] == x:
        return 1 + count(lst[1:], x)
    return count(lst[1:], x)


def power(x, n):
    if n == 0:
        return (1, 0)
    if n == 1:
        return (x, 0)
    if n % 2 == 0:
        rezultat, broj = power(x, n // 2)
        return (rezultat * rezultat, broj + 1)
    rezultat, broj = power(x, (n - 1) // 2)
    return (rezultat * rezultat * x, broj + 2)


def main():
    print('a)', digit_sum(2026))
    print('b)', count([1, 2, 1, 3, 1], 1))
    print('c)', power(2, 10))
    print('n | rekurzivno | obicno')
    for n in [10, 100, 1000, 1000000]:
        _, broj = power(2, n)
        print(n, '|', broj, '|', n - 1)


if __name__ == '__main__':
    main()
