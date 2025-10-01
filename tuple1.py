import numpy as np
arr = (1,2,3,4,5,4)
if(len(np.unique(arr)) != len(arr)):
    print("False")
else:
    print("True")