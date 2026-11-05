# -*- coding: utf-8 -*-
"""
Created on Tue Oct 13 21:19:29 2026

@author: leons
"""

def read_matrix(filename):
    matrica = []

    with open(filename, "r") as file:
        for red in file:
            red = red.split()
            novi_red = []
            for broj in red:
                novi_red.append(int(broj))

            matrica.append(novi_red)

    return matrica


def print_matrix(matrica):
    for red in matrica:
        for broj in red:
            print(broj, end=" ")
        print()