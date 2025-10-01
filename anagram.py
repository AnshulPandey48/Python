from collections import Counter
s1 = "geeks"
s2 = "kgeess"

if Counter(s1) == Counter(s2):
    print("True")
else:
    print("False")
    