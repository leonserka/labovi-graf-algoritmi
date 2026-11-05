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


def prosti_blizanci(rezultat):
    
    blizanci = []
    
    for i in range(len(rezultat) - 1):
        if rezultat[i + 1] - rezultat[i] == 2:
            blizanci.append((rezultat[i], rezultat[i + 1]))
    return blizanci

def main():
    n = int(input("unesi n: "))
    rezultat = prosti(n)
    blizanci = prosti_blizanci(rezultat)
    print(blizanci)
    
    
if __name__ == "__main__":
    main()
    
                
            
            
    