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
