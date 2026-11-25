import csv
import os
from graf import read_pajek, write_pajek, ispisi_graf, pretvori_graf

MAPA = os.path.dirname(os.path.abspath(__file__))
ULAZ = os.path.join(MAPA, "datoteke")


def ucitaj_stanice(datoteka):
    stanice = {}
    with open(datoteka, encoding="utf-8") as f:
        for red in f:
            a, b = red.strip().split(" - ")
            if a not in stanice:
                stanice[a] = set()
            if b not in stanice:
                stanice[b] = set()
            stanice[a].add(b)
            stanice[b].add(a)
    return stanice


def ucitaj_prati(datoteka):
    prati = {}
    with open(datoteka, encoding="utf-8") as f:
        for red in f:
            a, b = red.split()
            if a not in prati:
                prati[a] = set()
            if b not in prati:
                prati[b] = set()
            prati[a].add(b)
    return prati


def ucitaj_distance(datoteka):
    distance = {}
    with open(datoteka, encoding="utf-8", newline="") as f:
        citac = csv.reader(f)
        gradovi = next(citac)[1:]
        for red in citac:
            grad = red[0]
            distance[grad] = {}
            for susjed, udaljenost in zip(gradovi, red[1:]):
                if udaljenost not in ("-", ""):
                    distance[grad][susjed] = int(udaljenost)
    return distance


# 1. (d), (e)
def napravi_datoteke():
    podaci = [
        ("stanice", ucitaj_stanice(os.path.join(ULAZ, "stanice.txt")), False),
        ("prati", ucitaj_prati(os.path.join(ULAZ, "prati.txt")), True),
        ("distance", ucitaj_distance(os.path.join(ULAZ, "distance.csv")), True),
    ]
    for ime, stari_graf, directed in podaci:
        names, graph = pretvori_graf(stari_graf)
        putanja = os.path.join(MAPA, ime + ".net")
        write_pajek(putanja, names, graph, directed)
        novi_names, novi_graph, novi_directed = read_pajek(putanja)
        isti = (names, graph, directed) == (novi_names, novi_graph, novi_directed)
        print(ime + ".net - isti graf:", isti)
        assert isti


def main():
    for datoteka in ["euler.net", "k5.net", "mapa-europa.net", "football.net"]:
        names, graph, directed = read_pajek(os.path.join(ULAZ, datoteka))
        print("\n" + datoteka, "- usmjeren:", directed)
        ispisi_graf(names, graph)
    print("\nZapisivanje i provjera:")
    napravi_datoteke()


if __name__ == "__main__":
    main()
