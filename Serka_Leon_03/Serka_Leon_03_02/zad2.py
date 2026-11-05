# -*- coding: utf-8 -*-
"""
Created on Wed Oct 28 14:09:16 2026

@author: leons
"""

from mjerenje import measure
import math


def halvings(n):
    broj = 0
    while n > 1:
        n //= 2
        broj += 1
    return broj


def linear_search(lst, x):
    for i in range(len(lst)):
        if lst[i] == x:
            return i
    return -1


def binary_search(lst, x):
    lijevo = 0
    desno = len(lst) - 1
    while lijevo <= desno:
        sredina = (lijevo + desno) // 2
        if lst[sredina] == x:
            return sredina
        elif x < lst[sredina]:
            desno = sredina - 1
        else:
            lijevo = sredina + 1
    return -1


def in_set(s, x):
    return x in s


def main():
    print(f"{'n':>10} {'halvings':>10} {'log2(n)':>10} {'linear (s)':>14} {'binary (s)':>14} {'set (s)':>14}")
    for n in [10, 100, 1000, 10000, 100000, 1000000]:
        lst = list(range(n))
        s = set(lst)
        t_linear = measure(linear_search, lst, n)
        t_binary = measure(binary_search, lst, n)
        t_set = measure(in_set, s, n)
        print(f'{n:10d} {halvings(n):10d} {math.log2(n):10.2f} {t_linear:14.8f} {t_binary:14.8f} {t_set:14.8f}')


if __name__ == '__main__':
    main()
