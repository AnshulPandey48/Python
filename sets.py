"""
sets are unordered , unique storing container
"""
ids = {1,2,3,3,4}
roll = {1,9,2,3,4}
print(ids)
# adding elements in sets
ids.add(6)
print(ids)
ids.remove(2)
print(ids|roll) # union
print(ids&roll) # intersection hai (common elements)
print(ids)
ids.pop()
ids.pop()
print("ids::")
print(ids)
#pop remove first element from the sets
