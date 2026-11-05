# -*- coding: utf-8 -*-
"""
Created on Tue Oct 13 21:29:09 2026

@author: leons
"""

# A 

def anagrami(filename):
    d = {}

    with open(filename, "r") as file:
        for red in file:
            rijec = red.strip()
            sortirana_rijec = ''.join(sorted(rijec))

            if sortirana_rijec  not in d:
                d[sortirana_rijec] = []

            d[sortirana_rijec].append(rijec)

    return d


def dvi_najmanje(d):
    lista = []

    for kljuc in d:
        if len(d[kljuc]) >= 2:
            lista.append(d[kljuc])
    lista.sort()
    lista.sort(key=len, reverse=True)

    return lista

def anagrami_rijeci(d, rijec):
    lista = []
    sortirana_rijec = ''.join(sorted(rijec))

    if sortirana_rijec in d:
        for rjec in d[sortirana_rijec]:
            if rjec != rijec:
                lista.append(rjec)

    return lista

def main():
    d = anagrami("rijeci.txt")
    print("Dictionary:", d)
    grupe = dvi_najmanje(d)
    print("Grupe:", grupe)
    print(anagrami_rijeci(d, "stone"))

if __name__ == "__main__":
    main()