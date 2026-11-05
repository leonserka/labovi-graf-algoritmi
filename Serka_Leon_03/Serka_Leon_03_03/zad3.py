
from matrica import read_matrix, print_matrix
from mjerenje import measure


# (a) Zbroj matrica
def zbroj_matrica(a, b):
    if len(a) != len(b):
        return None

    if len(a[0]) != len(b[0]):
        return None

    c = []

    for i in range(len(a)):
        red = []

        for j in range(len(a[0])):
            red.append(a[i][j] + b[i][j])

        c.append(red)

    return c


# (b) Umnozak matrica
def umnozak_matrica(a, b):
    if len(a[0]) != len(b):
        return None

    c = []

    for i in range(len(a)):
        red = []

        for j in range(len(b[0])):
            suma = 0

            for k in range(len(b)):
                suma += a[i][k] * b[k][j]

            red.append(suma)

        c.append(red)

    return c


# (c) Jedinicna matrica
def identity(n):
    a = []

    for i in range(n):
        red = []

        for j in range(n):
            if i == j:
                red.append(1)
            else:
                red.append(0)

        a.append(red)

    return a


# (d) Obicno potenciranje
def matrix_power(a, k):
    rezultat = identity(len(a))

    for i in range(k):
        rezultat = umnozak_matrica(rezultat, a)

    return rezultat


# (e) Brzo potenciranje
def fast_matrix_power(a, k):
    if k == 0:
        return identity(len(a))

    if k == 1:
        return a

    if k % 2 == 0:
        pola = fast_matrix_power(a, k // 2)
        rezultat = umnozak_matrica(pola, pola)
        return rezultat

    else:
        pola = fast_matrix_power(a, (k - 1) // 2)
        rezultat = umnozak_matrica(pola, pola)
        rezultat = umnozak_matrica(rezultat, a)
        return rezultat


# Ispis rezultata
def ispisi(naziv, rezultat):
    print(naziv)

    if rezultat is not None:
        print_matrix(rezultat)
    else:
        print("Dimenzije matrica nisu odgovarajuce")

    print()


def main():
    a1 = read_matrix("A1.txt")
    b1 = read_matrix("B1.txt")
    a2 = read_matrix("A2.txt")
    b2 = read_matrix("B2.txt")
    p = read_matrix("P.txt")

    # (a) Zbroj
    ispisi("A1 + B1:", zbroj_matrica(a1, b1))
    ispisi("A2 + B2:", zbroj_matrica(a2, b2))

    # (b) Umnosci
    ispisi("A1 * B1:", umnozak_matrica(a1, b1))
    ispisi("B1 * A1:", umnozak_matrica(b1, a1))
    ispisi("A2 * B2:", umnozak_matrica(a2, b2))
    ispisi("B2 * A2:", umnozak_matrica(b2, a2))

    # (c) Jedinicna matrica
    ispisi("Jedinicna matrica:", identity(3))

    # (d) Potencije
    ispisi("P^2:", matrix_power(p, 2))
    ispisi("P^3:", matrix_power(p, 3))
    ispisi("P^100:", matrix_power(p, 100))

    # (e) Brzo potenciranje
    ispisi("Brzo P^100:", fast_matrix_power(p, 100))

    # (f) Mjerenje vremena
    for k in [100, 1000, 10000, 100000]:
        t1 = measure(matrix_power, p, k)
        t2 = measure(fast_matrix_power, p, k)

        print("k =", k)
        print("Obicno:", t1)
        print("Brzo:", t2)
        print()


if __name__ == "__main__":
    main()
