# how to join two series

import pandas as pd

a = pd.Series([3, 4, 1, 2, 0, 7])
b = pd.Series([8, 4, 6, 7, 5, 9])

c = a._append_internal(b)
print(c)                   # index is not in proper order, it repeats for second series.

d = a._append_internal(b, ignore_index=True)
print(d)                   # index is printed in proper order