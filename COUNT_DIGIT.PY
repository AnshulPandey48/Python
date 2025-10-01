import numpy as np
x = 20
n = x
count = 0
while n > 0:
    a = n % 10
    if a == 0:
        n = n //10
        continue
        
    if x % a == 0:
        count = count + 1
    n = n // 10
print(count)