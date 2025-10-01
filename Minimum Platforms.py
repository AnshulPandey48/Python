arrival = [900, 940, 950, 1100, 1500, 1800]
departure = [910, 1200, 1120,1130, 1900, 2000]

arrival.sort()
departure.sort()

n = len(arrival)

platform = 0
max_plat = 0

i , j = 0 , 0

while i < n:
    if arrival[i] <= departure[j]:
        platform +=1
        max_plat = max(max_plat,platform)
        i+=1
    else:
        platform -=1
        j+=1
print(max_plat)