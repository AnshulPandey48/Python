from functools import cmp_to_key
nums = [39,5,34,9]

def compare(x,y):
    if str(x) + str(y) > str(y) + str(x):
        return -1
    else:
        return 1

nums_sorted = sorted(nums,)