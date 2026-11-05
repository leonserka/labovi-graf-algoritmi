# -*- coding: utf-8 -*-
"""
Created on Wed Oct  7 17:12:48 2026

@author: Student
"""

def euklid(a,b):
    while b != 0:
        ostatak = a % b
        a = b
        b = ostatak
    return a
    
def je_pitagorina_trojka(a,b,c):
    if (a**2 + b**2 == c**2):
        return True
    else:
        return False
    
def main():
    N = int(input("Unesi N: "))
    rezultat = []

    for c in range(3, N + 1):
        for b in range(2, c):
            for a in range(1, b):
                if je_pitagorina_trojka(a, b, c) and euklid(a, b) == 1:
                    rezultat.append((a, b, c))

    print(rezultat)

if __name__ == '__main__':
    main()
                    