# -*- coding: utf-8 -*-
"""
Spyder Editor

This is a temporary script file.
"""

import math

def prosti(n):
    sito = [True] * (n + 1)
    sito[0] = False
    sito[1] = False
    
    i = 2
    
    while i <= math.sqrt(n):
        if sito[i]:
            j = i * i
            while j <= n:
                sito[j] = False
                j += i
        i += 1
        
    rezultat = []
    
    for i in range(2, n + 1):
        if sito[i]:
            rezultat.append(i)
    return rezultat


def  Goldbachova_slutnja(rezultat, n):
    slutnja = []
    
    for p in rezultat:
        q = n - p
        
        if q in rezultat and p <= q:
            slutnja.append((p, q))
    return slutnja    

def main():
    n = int(input("unesi n: "))
    
    if n % 2 != 0 or n <= 2:
        print("Broj mora biti paran i veći od 2!")
        return
    
    rezultat = prosti(n)
    slutnja = Goldbachova_slutnja(rezultat, n)
    print(slutnja)
    
    
if __name__ == "__main__":
    main()
    
                
            
            
    