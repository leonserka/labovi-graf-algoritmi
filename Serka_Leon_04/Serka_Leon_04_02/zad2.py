import os
from graf import (read_pajek, broj_vrhova, broj_bridova,
                  stupnjevi, najveci_stupanj, ulazni_izlazni_stupnjevi)

MAPA = os.path.dirname(os.path.abspath(__file__))


def main():
    datoteke = ["datoteke/euler.net", "datoteke/k5.net",
                "datoteke/mapa-europa.net", "datoteke/football.net",
                "stanice.net", "prati.net", "distance.net"]
    for datoteka in datoteke:
        putanja = os.path.join(MAPA, datoteka)
        names, graph, directed = read_pajek(putanja)
        print("\n" + os.path.basename(putanja))
        print("Broj vrhova:", broj_vrhova(graph))
        print("Broj bridova:", broj_bridova(graph, directed))
        print("Stupnjevi:")
        for vrh, stupanj in stupnjevi(graph, directed).items():
            print(names[vrh], stupanj)
        imena = []
        for vrh in najveci_stupanj(graph, directed):
            imena.append(names[vrh])
        print("Vrhovi s najvecim stupnjem:", imena)
        if directed:
            for weighted in (False, True):
                ulazni, izlazni = ulazni_izlazni_stupnjevi(graph, weighted)
                print("Ulazni i izlazni stupnjevi, weighted =", weighted)
                for vrh in graph:
                    print(names[vrh], ulazni[vrh], izlazni[vrh])


if __name__ == "__main__":
    main()
