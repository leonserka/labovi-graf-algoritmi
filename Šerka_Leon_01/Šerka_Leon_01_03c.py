# -*- coding: utf-8 -*-
"""
Created on Mon Oct 12 13:20:33 2026

@author: leons
"""

def zamjena(red):
    novi_red = []
    for broj in red:
        if broj % 2 != 0:
            novi_red.append("*")
        else:
            novi_red.append(" ")
    return novi_red

def pascal(n):
    red = [1]
    i = 0
    while i < n:
        print(" " * (n - i - 1) + ' '.join(zamjena(red)))
        novi = [1]
        for j in range(len(red) - 1):
            novi.append(red[j] + red[j + 1])
        novi.append(1)
        red = novi
        i += 1
        
def main():
    pascal(16)

if __name__ == '__main__':
    main()