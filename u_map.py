import pandas as pd
import numpy as np

arr = np.array("2,3,1,2,1,1,2,1,1,4,6".split(","), dtype=int)
print("Length:", len(arr))

# Count frequencies
freq = {}
for num in arr:
    if num in freq:
        freq[num] += 1
    else:
        freq[num] = 1
print("Frequencies:", freq)

# Find the most occurring element
most_occurring = max(freq, key=freq.get)
print("Most occurring element:", most_occurring)
print("Occurs:", freq[most_occurring], "times")
# most_occuring -> key
#freq[most_occuring] -> values 