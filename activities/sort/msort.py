"""Merge sort.

Inspired by https://introcs.cs.princeton.edu/java/42sort/Merge.java.html.
"""

import random
import time

def _merge(a : list[int], aux : list[int], lo : int, mid : int, hi : int) -> None:
    i = lo
    j = mid
    for k in range(lo, hi):
        if    i == mid:    aux[k] = a[j]; j += 1 # low section is exhausted
        elif  j == hi:     aux[k] = a[i]; i += 1 # hi section is exhausted
        elif  a[i] < a[j]: aux[k] = a[i]; i += 1
        else:              aux[k] = a[j]; j += 1

    for k in range(lo, hi):
        a[k] = aux[k]

def _sort(a : list[int], aux : list[int], lo : int, hi : int) -> None:
    """Sort elements a[lo:hi]."""
    # Base case
    if hi - lo <= 1:
        return

    # Sort each of the two halves
    mid = (lo + hi)//2
    _sort(a, aux, lo, mid)
    _sort(a, aux, mid, hi)

    # Merge the two halves
    _merge(a, aux, lo, mid, hi)

def sort(a : list[int]) -> None:
    """Sort a list of integers in ascending order using the Merge Sort
    algorithm.
    """
    n = len(a)
    aux = [0]*n
    _sort(a, aux, 0, n)



def time_sort(n : int) -> float:
    """Return the number of seconds it takes to sort a list of `n` integers.
    """
    a = gen_array_of_random_ints(n)
    start = time.time()
    sort(a)
    end = time.time()
    return end - start

def gen_array_of_random_ints(n : int) -> list[int]:
    xs = []
    for _ in range(n):
        xs.append(random.randint(-100_000, +100_000))
    return xs

def main():
    """Display the impact on a function's running time when doubling the input
    size.
    """
    n = 16
    prev = time_sort(n)
    print('{:>9} {:>6}'.format('n', 'ratio'))
    while True:
        n *= 2
        next = time_sort(n)
        print('{:-9} {:-6.1f}'.format(n, next/prev))
        prev = next

if __name__ == '__main__':
    main()
