# -*- coding: utf-8 -*-
"""
Created on Mon Oct 12 14:18:52 2026

@author: leons
"""

def sifriraj(tekst, k):
    mala = "abcdefghijklmnopqrstuvwxyz"
    velika = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    rezultat = ""
    
    for slovo in tekst:
        if slovo in mala:
            indeks = mala.index(slovo)
            novi_indeks = (indeks + k) % 26
            rezultat += mala[novi_indeks]
        elif slovo in velika:
            indeks = velika.index(slovo)
            novi_indeks = (indeks + k) % 26
            rezultat += velika[novi_indeks]
        else:
            rezultat += slovo
    return rezultat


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
def main():
    
    tekst1 = "Python je jezik za ucenje algoritama."
    tekst2 = "Sbwkrq mh mhcln cd xfhqmh dojrulwdpd."
    print(sifriraj(tekst1, 3))
    print(desifriraj(tekst2, 3))
            
if __name__ == '__main__':
    main()