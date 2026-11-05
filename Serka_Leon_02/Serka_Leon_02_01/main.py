# -*- coding: utf-8 -*-
"""
Created on Tue Oct 13 21:21:03 2026

@author: leons
"""

from matrica import read_matrix, print_matrix


def kopno(matrica):
    cnt = 0
    najvisa_tocka = 0
    redak_najvie = 0
    stupac_najvise = 0

    for row in range(len(matrica)):
        for column in range(len(matrica[row])):

            if matrica[row][column] > 0:
                cnt += 1
            if matrica[row][column] > najvisa_tocka:
                najvisa_tocka = matrica[row][column]
                redak_najvie = row
                stupac_najvise = column

    return cnt, (najvisa_tocka, redak_najvie, stupac_najvise)


def vrhovi(matrica):
    lista_vrhova = []

    for row in range(1, len(matrica) - 1):
        for column in range(1, len(matrica[row]) - 1):

            if (matrica[row][column] > matrica[row - 1][column] and
                matrica[row][column] > matrica[row + 1][column] and
                matrica[row][column] > matrica[row][column - 1] and
                matrica[row][column] > matrica[row][column + 1]):

                lista_vrhova.append((row, column))

    return lista_vrhova

def rub_obale(matrica):
    cnt = 0

    for row in range(1, len(matrica) - 1):
        for col in range(1, len(matrica[row]) - 1):

            if (matrica[row][col] > 0 and
                (matrica[row - 1][col] == 0 or
                 matrica[row + 1][col] == 0 or
                 matrica[row][col - 1] == 0 or
                 matrica[row][col + 1] == 0)):

                cnt += 1

    return cnt


def znakovi(matrica):
    karta = []

    for row in range(len(matrica)):
        redak = ""

        for col in range(len(matrica[row])):

            if matrica[row][col] == 0:
                redak += "~"

            elif (matrica[row - 1][col] == 0 or
                  matrica[row + 1][col] == 0 or
                  matrica[row][col - 1] == 0 or
                  matrica[row][col + 1] == 0):
                redak += "#"

            else:
                redak += "o"

        karta.append(redak)

    return karta


def main():
    matrica = read_matrix("otok.txt")
    print_matrix(matrica)
    print(kopno(matrica))
    print(vrhovi(matrica))
    print(rub_obale(matrica))
    karta = znakovi(matrica)

    for red in karta:
        print(red)
        
if __name__ == "__main__":
    main()