import numpy as np
arr = [12 ,9 ,8 ,30, 23, 11 ,23]
n = len(arr)
i ,j = 0, n 
while i < j:
    if arr[i] < arr[j-1]:   
        i = i + 1
    elif arr[i] > arr[j-1]:
        arr[i],arr[j-1] = arr[j-1],arr[i]
        i = i + 1
        #j = j - 1
    else:
        j = j -1 
print(arr)
        
    