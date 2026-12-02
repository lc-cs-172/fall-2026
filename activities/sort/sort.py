"""Selection sort.
"""
import random
import time

def sort(a : list[int]) -> None:
    """Sort a list of integers in ascending order using the Selection Sort
    algorithm. It is O(n^2) on average, in the best case, and in the worst case.
    It requires O(1) auxiliary storage.
    """
    n = len(a)
    for i in range(n - 1):
        index_of_min = i
        j = i + 1
        while j < n:
            if a[j] < a[index_of_min]:
                index_of_min = j
            j += 1
        a[i], a[index_of_min] = a[index_of_min], a[i]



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
