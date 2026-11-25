import os
from graf import read_pajek, ispisi_vrh
from graf import ulazni_izlazni_stupnjevi

MAPA = os.path.dirname(os.path.abspath(__file__))


# 4. (c)
def samo_izvoze(names, graph):
    uvoz, izvoz = ulazni_izlazni_stupnjevi(graph, weighted=True)
    drzave = []
    for vrh in graph:
        if izvoz[vrh] > 0 and uvoz[vrh] == 0:
            drzave.append(names[vrh])
    return drzave


# 4. (d)
def ispisi_izvoz(names, graph, drzava):
    if drzava not in names:
        print("Nepoznata drzava:", drzava)
        return
    ispisi_vrh(names, graph, names.index(drzava))


def main():
    names, graph, _ = read_pajek(os.path.join(MAPA, "datoteke", "football.net"))
    uvoz, izvoz = ulazni_izlazni_stupnjevi(graph, weighted=True)

    # 4. (a)
    print("Drzava | izvoz | uvoz")
    for vrh in graph:
        print(f"{names[vrh]} | {izvoz[vrh]:g} | {uvoz[vrh]:g}")

    # 4. (b)
    print("\nPet najvecih uvoznika (authorities):")
    poredak = sorted(graph, key=uvoz.get, reverse=True)
    for vrh in poredak[:5]:
        print(names[vrh], f"{uvoz[vrh]:g}")

    print("\nNajveci izvoznici (hubs):")
    najvise = max(izvoz.values())
    for vrh in graph:
        if izvoz[vrh] == najvise:
            print(names[vrh], f"{izvoz[vrh]:g}")

    print("\nDrzave koje samo izvoze:", ", ".join(samo_izvoze(names, graph)))
    print("\nIzvoz Hrvatske (drzavu mozete promijeniti u pozivu funkcije):")
    ispisi_izvoz(names, graph, "CRO")


if __name__ == "__main__":
    main()
