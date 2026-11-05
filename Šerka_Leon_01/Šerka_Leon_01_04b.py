# -*- coding: utf-8 -*-
"""
Created on Mon Oct 12 14:18:52 2026

@author: leons
"""


def desifriraj(tekst, k):
    mala = "abcdefghijklmnopqrstuvwxyz"
    velika = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    rezultat = ""
    
    for slovo in tekst:
        if slovo in mala:
            indeks = mala.index(slovo)
            novi_indeks = (indeks - k) % 26
            rezultat += mala[novi_indeks]
        elif slovo in velika:
            indeks = velika.index(slovo)
            novi_indeks = (indeks - k) % 26
            rezultat += velika[novi_indeks]
        else:
            rezultat += slovo
    return rezultat

def pomak(tekst):
    lista = []
    for k in range(1,26):   
        lista.append(desifriraj(tekst, k))
    return lista

def main():
    tekst = ("Yl gupkmlxl cupdlglxz klolevp tk lwrzctelxl, "
         "l klolnt df klytxwutgt t vzctdyt.")

    k = 1
    for tekst in pomak(tekst):
        print(k, tekst)
        k += 1
            
if __name__ == '__main__':
    main()