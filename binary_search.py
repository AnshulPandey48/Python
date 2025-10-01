arr = [1, 1, 1, 2, 2, 3, 3, 3, 3, 3, 3, 4, 4, 4, 5, 5, 5]
#binary search only work on sorted array
k = 3
low = 0
high = len(arr) -1
while(low <= high):
    mid = (low + high) // 2
    if arr[mid] == k:
        result = mid
        high = mid -1
    elif arr[mid] < k:
        low = mid+1
    else:
        high = mid -1

if result != -1:
    print(result)
else:
    print("Not found!!")
        

            