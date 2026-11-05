# -*- coding: utf-8 -*-
"""
Created on Wed Oct 28 14:17:06 2026

@author: leons
"""


# (a) Citanje datoteke
def ucitaj_stanice(datoteka):
    stanice = {}

    with open(datoteka, "r", encoding="utf-8") as f:
        for red in f:
            a, b = red.strip().split(" - ")

            if a not in stanice:
                stanice[a] = set()

            if b not in stanice:
                stanice[b] = set()

            stanice[a].add(b)
            stanice[b].add(a)

    return stanice


# (b) Broj susjeda
def broj_susjeda(stanice):
    rezultat = {}

    for stanica in stanice:
        rezultat[stanica] = len(stanice[stanica])

    return rezultat


# Stanica s najvise susjeda
def najvise_susjeda(stanice):
    najveca = None
    najveci_broj = -1

    for stanica in stanice:
        broj = len(stanice[stanica])

        if broj > najveci_broj:
            najveci_broj = broj
            najveca = stanica

    return najveca


# Krajnje stanice
def krajnje_stanice(stanice):
    rezultat = []

    for stanica in stanice:
        if len(stanice[stanica]) == 1:
            rezultat.append(stanica)

    return rezultat


# (c) Provjera rute
def provjeri_rutu(stanice, ruta):
    for i in range(len(ruta) - 1):
        if ruta[i] not in stanice:
            return False

        if ruta[i + 1] not in stanice[ruta[i]]:
            return False

    return True


def main():
    stanice = ucitaj_stanice("stanice.txt")

    print("Stanice i susjedi:")
    print(stanice)

    print("Broj susjeda:")
    print(broj_susjeda(stanice))

    print("Stanica s najvise susjeda:")
    print(najvise_susjeda(stanice))

    print("Krajnje stanice:")
    print(krajnje_stanice(stanice))

    ruta1 = ["pazar", "HNK", "opcina", "sukoisanska"]
    ruta2 = ["pazar", "opcina"]

    print("Ruta 1:", provjeri_rutu(stanice, ruta1))
    print("Ruta 2:", provjeri_rutu(stanice, ruta2))


if __name__ == "__main__":
    main()
