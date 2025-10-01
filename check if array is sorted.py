import numpy as np
#I/P -> 10 , 20 , 30 , 40 , 50 , YES SORTED return tupe bool
arr = [10,20,310,50,60]
n = len(arr)
for i in range(n-1):
    if arr[i] > arr[i+1]:
        print(False)
        break
    
print(True)
    