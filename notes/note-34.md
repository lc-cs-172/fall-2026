# Note 34

## Order of growth: Amortized analysis

The `push` method in our `ArrayStack` implementation of a stack may call the
helper method `_resize` under some circumstances. This helper method contains
a loop iterating over all elements currently on the stack. Does that fact
implies that the order of growth of `push` is *not* $O(1)$?

## Memory management

The `_resize` method in our `ArrayStack` implementation allocates some memory
when it executes the statement

```
items = [None] * new_capacity
```

In other words, our code contains explicit statements that must allocate memory.
But nowhere do we see code that deallocates memory no longer in use. Is that
safe? Why are such statements not necessary?

In today's class we'll discuss how Python (and other automatic memory management
languages) manage memory and some of its implications.
