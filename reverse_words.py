import numpy as np
s = ".v.f..ca"
words = [w for w in s.split('.') if w]
words.reverse()
res = '.'.join(words)
print(res)