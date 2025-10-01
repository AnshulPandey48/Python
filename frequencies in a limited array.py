import numpy as np
from collections import Counter
arr = [2,1,1,4]
#O/P -> 2,1,0,1
n = len(arr)
x = Counter(arr)
for i in range(1,n+1):
    print(x.get(i,0))