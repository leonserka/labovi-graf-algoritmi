# -*- coding: utf-8 -*-
"""
Created on Tue Oct 13 21:31:00 2026

@author: leons
"""

#A
def ucitaj_udaljenosti(filename):
    gradovi = []
    matrica = []
    
    with open(filename, "r") as file:
        prvi = file.readline().strip().split(",")
        gradovi = prvi[1:]
        for red in file:
            podatci = red.strip().split(",")
            novi_red = []

            for udaljenost in podatci[1:]:
                if udaljenost == "-":
                    novi_red.append(0)
                else:
                    novi_red.append(int(udaljenost))
            matrica.append(novi_red)

    return gradovi, matrica

#B
def napravi_dict(gradovi, matrica):
    d = {}

    for red in range(len(gradovi)):
        grad = gradovi[red]
        d[grad] = {}

        for col in range(len(gradovi)):
            drugi_grad = gradovi[col]
            d[grad][drugi_grad] = matrica[red][col]

    return d

#C
def najblizi(d, grad, k):
    lista = []

    for drugi_najblizi in d[grad]:
        if drugi_najblizi != grad:
            lista.append((d[grad][drugi_najblizi], drugi_najblizi))

    lista.sort()
    return lista[:k]

#D
def najudaljeniji(d):
    najveca_udaaljenost = 0
    grad1 = None
    grad2 = None

    for grad in d:
        for drugi_grad in d[grad]:
            if d[grad][drugi_grad] > najveca_udaaljenost:
                najveca_udaaljenost = d[grad][drugi_grad]
                grad1 = grad
                grad2 = drugi_grad

    return grad1, grad2, najveca_udaaljenost

#E
def nesimetricni(d):
    lista = []

    for grad in d:
        for drugi_grad in d[grad]:
            if d[grad][drugi_grad] != d[drugi_grad][grad]:
                lista.append((grad, drugi_grad))

    return lista

def main():
    gradovi, matrica = ucitaj_udaljenosti("distance.csv")
    print(gradovi)
    for red in matrica:
        print(red)
    d = napravi_dict(gradovi, matrica)
    print(d["Paris"]["Rome"])
    print(najblizi(d, "Vienna", 3))
    print(najudaljeniji(d))
    print(nesimetricni(d))



if __name__ == "__main__":
    main()