# head() is used to collect first 5 datas

import numpy as np
import pandas as pd

a = np.arange(1, 51)
b = pd.Series(a)

print(b.head())        # collects first 5
print(b.head(2))       # collects first 2
print(b.head(10))      # collects first 10