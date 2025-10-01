from collections import OrderedDict
str = "zvvo"
# cant use set because it returns unordered elements
a = OrderedDict((k,True)for k in str)
#z -> true , v -> true , o -> true
print(a)
res = ''.join(a)
print(res)