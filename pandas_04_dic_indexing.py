# create a dictionary with keys 'id', 'fname', 'lname', 'age', 'prof', 'loc',
# and convert it into series.

import pandas as pd

dic = {'id': 101, 'fname': 'Anju', 'lname': 'K', 'age': 26, 'prof': 'Python', 'loc': 'ekm'}

a = pd.Series(dic)      # keys of dic will become index
print(a)

b = pd.Series(dic, index=['fname', 'prof', 'loc'])
print(b)           # only the specified key value pair is collected

# but this is not possible with list or tuple

c = pd.Series([2, 1, 6, 8, 9], index=[2, 0, 1, 3, 4])
print(c)        # element corresponding to the index is not printed.