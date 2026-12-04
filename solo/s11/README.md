# Assignment #11: Quicksort

Your friend Joe needs the implementation of a sorting algorithm that is fast on
average and has modest auxiliary memory needs. Joe does not need the algorithm
to be stable. You offer to implement the classic Quicksort algorithm devised by
the late Tony Hoare.

## Quicksort

Quicksort is another divide-and-conquer algorithm with the following steps:

1. Select an arbitrary element in the array. Call that element the *pivot*.

2. In one single scan, partition the array so that all elements smaller than
   pivot are grouped on the left, all elements greater or equal to pivot are
   grouped on the right, and the pivot in between.

3. Recursively go through the same steps with the left elements of the partition
   and then its right elements.

4. Return immediately when a partition contains one element or less.

## Details

I'm providing you with two files:

* `qsort.py`: a template that when run executes the doubling hypothesis

* `qsort_test.py`: unit tests for the implementation of sort (do not modify this
   file)

## Task 1

Implement Quicksort by filling in the `sort` function in `qsort.py`. You may
want to write one or two helper functions. Make sure all unit tests pass and
the timing test (i.e., doubling hypothesis) confirms that your implementation of
the algorithm is $O(n log n)$ (i.e., the ratio between successive runs of the
doubling hypothesis is around 2.0).

The crux of this algorithm lies in the partition of the array. I strongly
suggest that you walk through your partitioning scheme on a piece of paper first
with the following array of eight numbers:

```
5 4 7 9 1 3 7 5
```

## Task 2

Think of an input pattern that would cause consistently very unbalanced
partitions in your implementation of Quicksort. Modify
`gen_array_of_random_ints` so that it generates such a pattern consistently (it
doesn't need to be random, it just needs to produce the pathological pattern).
How does it affect the run time of Quicksort? In other words, what seems to be
the ratio of runtimes between successive runs of the doubling hypothesis?

## What to hand in

* `qsort.py` with your implementation of Quicksort and your modifications to
  `gen_array_of_random_ints`.
* `task2.txt` with your observations about the runtime of Quicksort on
  pathological input. A single paragraph should suffice.
