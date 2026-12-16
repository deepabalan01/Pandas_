# tail() in pandas - collects last 5 datas

import numpy as np
import pandas as pd

a = np.arange(1, 1001)
b = pd.Series(a)
print(b.tail())           # collects last 5 datas
print(b.tail(2))          # collects last 2 datas
print(b.tail(10))         # collects last 10 datas