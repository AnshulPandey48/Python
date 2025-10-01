"""
Tuples are imutable , and ordered 
they are faster than list
"""
box = (0,0,10,120)
print(box[2])
print(box[3]) 
# to convert the tuples into list
y = list(box)
y[0] = 3    
#convert back again list to tuples  
x = tuple(y)
print(x)