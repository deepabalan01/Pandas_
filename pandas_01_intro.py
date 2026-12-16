# Introduction to pandas

import pandas as pd
a = pd.Series([3, 4, 52])
print(a)
print(a.ndim)
print(a.size)
print(a.shape)

# create a tuple and convert it into series
b = pd.Series((1, 3, 4, 6, 8))
print(b)
print(b.ndim)
print(b.size)
print(b.shape)

print('*'*100)
c = pd.Series({'a': 'deepa', 'b': 'thrissur', 'c': 'data scientist'})
print(c)
print(c.ndim)
print(c.size)
print(c.shape)

# 1 to 50 elements convert to Series

import numpy as np
a = np.arange(1, 51)
b = pd.Series(a)
print(b)