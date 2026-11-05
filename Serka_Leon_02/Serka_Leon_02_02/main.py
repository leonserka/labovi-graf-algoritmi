# -*- coding: utf-8 -*-
"""
Created on Tue Oct 13 21:24:53 2026

@author: leons
"""

def ucitaj_pracenja(filename):
    d = {}

    with open(filename, "r") as file:
        for red in file:
            osoba, prati = red.split()
            if osoba not in d:
                d[osoba] = set()
            d[osoba].add(prati)

    return d

def obrnuto_pracenje(ucitaj_pracenja):
    novi_d = {}
    for osoba in ucitaj_pracenja:
        for prati in ucitaj_pracenja[osoba]:
            if prati not in novi_d:
                novi_d[prati] = set()
            novi_d[prati].add(osoba)

    return novi_d

def medusobno(ucitaj_pracenja):
    lista = []

    for osoba in ucitaj_pracenja:
        for prati in ucitaj_pracenja[osoba]:

            if prati in ucitaj_pracenja and osoba in ucitaj_pracenja[prati] and osoba < prati:
                lista.append((osoba, prati))

    lista.sort()
    return lista


def najvise_pratitelja(obrnuto_pracenje):
    max_pratitelja = 0
    osoba_max = None

    for osoba in obrnuto_pracenje:
        broj_pratitelja = len(obrnuto_pracenje[osoba])
        if broj_pratitelja > max_pratitelja:
            max_pratitelja = broj_pratitelja
            osoba_max = osoba

    return osoba_max, max_pratitelja

def nitko_ne_prati(d, ob):
    lista = []

    for osoba in d:
        if osoba not in ob:
            lista.append(osoba)

    return lista

def ne_uzvracaju(d, osoba):
    lista = []

    for prati in d[osoba]:
        if prati not in d or osoba not in d[prati]:
            lista.append(prati)

    lista.sort()
    return lista

def main():
    filename = "prati.txt"
    d = ucitaj_pracenja(filename)
    ob = obrnuto_pracenje(d)
    m = medusobno(d)
    for osoba in d:
        print(osoba, d[osoba])
    print("\n")
    for osoba in ob:
        print(osoba, ob[osoba])
    print("\n")
    for osoba, prati in m:
        print(osoba, prati)
    print("\n")
    print(najvise_pratitelja(ob))
    print("\n")
    print(nitko_ne_prati(d, ob))
    print("\n")
    print(ne_uzvracaju(d, "cvita"))


if __name__ == "__main__":
    main()