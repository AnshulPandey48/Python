value = [60, 100, 120]
wt = [10, 20, 30]
cap =50
profit = 0
if len(value) != len(wt):
    print(0)
    exit()
n = len(value)

items = list(zip(value,wt))
#key is a parameter which defines the sorting rule
items.sort(key=lambda x: x[0]/x[1], reverse= True)
for v,w in items:
    if cap < w:
        profit += cap/w* v
    else:
        profit += v
        cap -= w
print(profit)
    