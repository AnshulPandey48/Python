"""
greedy appraoch
Input: arr[] = [1, 3, 5, 8, 9, 2, 6, 7, 6, 8, 9]
O/P: 3
"""
import numpy as np
def minJumps(arr):
    n = len(arr)
    #edge cases
    if n <=1:
        return -1
    if arr[0] == 0:
        return -1
    jumps = 0
    step = arr[0]
    maxReach = arr[0]
    for i in range(1,n):
        if i == n-1:
            return jumps + 1
        maxReach = max(maxReach,i + arr[i])
        step -=1
        if step == 0:
            jump +=1
            if i > maxReach:
                return -1
            step = maxReach -i
    return -1