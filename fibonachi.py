import numpy as np
n = 7
#0 , 1 , 1 , 2 , 3 , 5  , 8 , 13
x1 = 0
x2 = 1

for i in range(n-1):
    res = x2 + x1
    x1 = x2
    x2 = res
print(res)