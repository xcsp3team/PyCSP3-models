"""
This is [Problem 044](https://www.csplib.org/Problems/prob044/) at CSPLib:

The ternary Steiner problem of order n consists of finding a set of n.(n−1)/6 triples of distinct integer
elements in {1...n} such that any two triples have at most one common element.

## Example
  A solution for n=7 is:
 ```((1, 2, 3), (1, 4, 5), (1, 6, 7), (2, 4, 6), (2, 5, 7), (3, 4, 7), (3, 5, 6))```

## Data
  A number n, the number of integers.

## Model
  constraints: Table

## Execution
  python Steiner3.py -data=number

## Links
  - https://www.csplib.org/Problems/prob044/

## Tags
  academic, csplib
"""

from pycsp3 import *

n = data or 6

nTriples = (n * (n - 1)) // 6

T = {(i1, i2, i3, j1, j2, j3) for (i1, i2, i3, j1, j2, j3) in product(range(1, n + 1), repeat=6) if
     different_values(i1, i2, i3) and different_values(j1, j2, j3) and len({i for i in {i1, i2, i3} if i in {j1, j2, j3}}) <= 1}

# x[i] is the ith triple of values
x = VarArray(size=[nTriples, 3], dom=range(1, n + 1))

satisfy(
    # each triple must be formed of strictly increasing integers
    [Increasing(triple, strict=True) for triple in x],

    # each pair of triples must share at most one value
    [(triple1 + triple2) in T for (triple1, triple2) in combinations(x, 2)]
)

""" Comments
1) It is faster to use a list than a set for the table T

2) data used for the 2026 competition are: [7, 8, 9, 10, 11, 12, 13, 14]
"""
