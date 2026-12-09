# Note 40

## Associative arrays

According to [Wikipedia](https://en.wikipedia.org/wiki/Associative_array),

> [An] associative array, key-value store, map, symbol table, or dictionary is
> an abstract data type that stores a collection of key/value pairs, such that
> each possible key appears at most once in the collection. It supports
> 'lookup', 'remove', and 'insert' operations.

Operation | Python code
-|-
Creation  | `tel = dict()`
Lookup    | `tel['jane']`
Remove    | `del(tel['jane'])`
Insert    | `tel['jane'] = '503-555-1234'`

## A snippet of a Python program

```python
# --- If 1/1/1980 is Day 1, and today is Day d counting from there,
# --- determine the Year y of today.
y = 1980
while d > 365:
    if leap_year(y):
        if d > 366:
            d = d - 366
            y = y + 1
    else:
        d = d - 365
        y = y + 1
# Today is in Year y
```

* Is this code correct?

* What strategies would you consider to convince yourself that this code is
  doing what it is intending to do?
