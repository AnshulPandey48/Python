def isperfect(arr):
    n = len(arr)
    i = 0
    while i + 1 < n and arr[i] < arr[i+1]:
        i +=1
    while i + 1 < n and arr[i] == arr[i+1]:
        i +=1
    while i+1 < n and arr[i] > arr[i+1]:
        i =+1
    return i == n -1 # will return true if i reached n -1

    