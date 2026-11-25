import os
from graf import read_pajek
from graf import stupnjevi, broj_bridova

MAPA = os.path.dirname(os.path.abspath(__file__))


# 3. (a)
def eulerov_graf(graph):
    neparni = []
    for vrh, stupanj in stupnjevi(graph).items():
        if stupanj % 2 == 1:
            neparni.append(vrh)
    if len(neparni) == 0:
        return "Eulerov", neparni
    if len(neparni) == 2:
        return "polu-Eulerov", neparni
    return "nije Eulerov", neparni


# 3. (c)
def provjeri_eulerovu_stazu(names, graph, ruta):
    if not ruta or ruta[0] == ruta[-1]:
        return False
    indeksi = {}
    for i in range(len(names)):
        indeksi[names[i]] = i
    for ime in ruta:
        if ime not in indeksi:
            return False

    koristeni = set()
    for i in range(len(ruta) - 1):
        a = indeksi[ruta[i]]
        b = indeksi[ruta[i + 1]]
        if b not in graph[a]:
            return False
        brid = (min(a, b), max(a, b))
        if brid in koristeni:
            return False
        koristeni.add(brid)

    return len(koristeni) == broj_bridova(graph)


def main():
    for datoteka in ["datoteke/euler.net", "datoteke/k5.net",
                     "datoteke/mapa-europa.net", "stanice.net"]:
        putanja = os.path.join(MAPA, datoteka)
        names, graph, _ = read_pajek(putanja)
        vrsta, neparni = eulerov_graf(graph)
        print(os.path.basename(putanja) + ":", vrsta)
        imena = []
        for vrh in neparni:
            imena.append(names[vrh])
        print("Vrhovi neparnog stupnja:", imena)

    # 3. (b)
    _, stanice, _ = read_pajek(os.path.join(MAPA, "stanice.net"))
    vrsta, neparni = eulerov_graf(stanice)
    pitanje = "\nMoze li autobus proci svakim bridom tocno jednom?"
    if vrsta == "nije Eulerov":
        print(pitanje, "Ne")
    else:
        print(pitanje, "Da")
    print("Broj stanica neparnog stupnja:", len(neparni))

    names, graph, _ = read_pajek(os.path.join(MAPA, "datoteke", "euler.net"))
    ruta = ["A", "B", "C", "D", "A", "E", "B", "D", "E"]
    print("\nRuta:", ruta)
    print("Eulerova staza:", provjeri_eulerovu_stazu(names, graph, ruta))
    print("Nepotpuna ruta:", provjeri_eulerovu_stazu(names, graph, ruta[:-1]))
    print("Ponovljeni brid:",
          provjeri_eulerovu_stazu(names, graph, ruta + ["D", "E"]))


if __name__ == "__main__":
    main()
