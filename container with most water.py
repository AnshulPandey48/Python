arr = [1,8,6,2,5,4,8,3,7]
#/op = 49
if len(arr) == 0:
    print("-1")
    exit()
left,right = 0 , len(arr)-1
width = 0
max_area = 0
current_area = 0
while left < right:
    current_area = min(arr[left],arr[right]) * (right - left)
    max_area = max(current_area,max_area)
    if arr[left] < arr[right]:
        left+=1
    else:
        right-=1
print(max_area)
