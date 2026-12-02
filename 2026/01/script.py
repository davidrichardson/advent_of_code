import sys
from collections import Counter

def mult_3(l):
    return l[0][0] * l[1][0] * l[2][0]

c = Counter(((int(l.rstrip())) for l in sys.stdin))

ids_in_order = c.most_common()

a = mult_3(ids_in_order[:3])
b = mult_3(ids_in_order[-3:])

print(a)
print(b)