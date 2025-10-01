import numpy as np
arr = [4,1,3,9,7]
#o/p -> 1 , 3 , 4, 7 , 9 accending order
n = len(arr)
i = 0
j = 1
for i in range(n):
    for j in range(n-1):
        if arr[i] < arr[j]:
            arr[i] , arr[j] = arr[j],arr[i]
print(arr)