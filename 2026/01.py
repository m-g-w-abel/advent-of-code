import numpy as np
from collections import Counter

with open("1.in") as f:
    ids = [int(x) for x in f.read().strip().split("\n")]


c = Counter(ids)
s = sorted(set(ids), key=lambda x: c[x], reverse=True)
most = s[:3]
least = s[-3:]

print(np.prod(most))
print(np.prod(least))
