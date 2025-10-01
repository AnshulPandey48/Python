#broadcasting -> do operation on array without looping
import numpy as np
a = np.array([1,2,3]) #shape -> 3 , 
b = np.array([[10],[20]]) # shape -> 2 , 1
print(a + b)
#broadcasting rules -> NumPy tries to match shapes from the right side


    