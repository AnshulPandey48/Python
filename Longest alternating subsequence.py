#arr = [1,5,4]
import numpy as np
def alternatingMaxLength(arr):
    n = len(arr)
    count = 1
    first , second = True, True
    for i in range(1,n):
        if first and arr[i] < arr[i-1]:
            count = count + 1
            first , second = False, True
        if second and arr[i] > arr[i-1]:
            count = count +1 
            first , second = True, False
    return count

def main():
    arr = [1,5,3]
    res = alternatingMaxLength(arr)
    print(res)
if __name__ == "__main__":
    main()
        
    