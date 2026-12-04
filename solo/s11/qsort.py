"""Quicksort.
"""

__author__ = 'FILL YOUR NAME HERE'

import random
import time
import sys

def sort(a : list[int]) -> None:
    """Sort a list of integers in ascending order using the Quicksort algorithm.
    """
    n = len(a)
    pass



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
    sys.setrecursionlimit(2097152)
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
