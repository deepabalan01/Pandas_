# create 2 series with number of elements in the series same.

import pandas as pd

a = pd.Series([2, 3, 4, 5, 1])
b = pd.Series([1, 2, 3, 4, 1])

# Addition of two series using add function

c = a.add(b)
print(c)

d = a.subtract(b)
print(d)

e = b.subtract(a)
print(e)

f = a.multiply(b)
print(f)

g = a.divide(b)
print(g)