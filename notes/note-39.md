# Note 39

## References

### Alias

Two distinct references to the same object are referred to as *aliases*.

### Dangling pointer

The C programming language is famous for its use of pointers. You can think of
them as typeless references to arbitrary areas of memory.

In C, the user is in charge of all aspects of memory management including
freeing memory after its last use. A careless programmer may free a piece of
memory before last use. In such a case, the program still holds a pointer to
some area of memory that is now considered freed. We qualify such a pointer as
*dangling*.

As stated earlier, correct memory management is very difficult to achieve. That
is why recent programming languages, such as Python and Java, automate the
process of reclaiming unused memory. Speaking plainly, the programmer no longer
needs to free any pieces of unused memory *explicitly*. This task is now the
responsibility of the programming language runtime system through a process
known as *garbage collection*. In particular, the problem of a dangling pointer
that plagued C programmers is a thing of the past in programming languages such
Python.

### Memory leak

A *memory leak* characterizes a situation where a particular piece of memory is
considered allocated but no longer reachable by the program responsible for its
allocation. Strictly speaking you cannot have memory truly unreachable in
Python. This is because unreachable memory will be garbage collected. Still your
program may litter.
