arr1 = [3, 1, 1]
arr2 = [6, 5, 4]
#applying greedy algorithm
if len(arr1) != len(arr2):
    print("Failed")
    exit()
n = len(arr1)
arr2.sort(reverse = True)
sum = 0
for i in range(0,n-1):
    sum += arr1[i]*arr2[i] 
print(sum)



