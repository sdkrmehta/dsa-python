from itertools import accumulate
from operator import sub

def subArrayRanges(a):
    return sum(q for i in range(len(a)) 
        for q in map(sub,accumulate(a[i:],max),accumulate(a[i:],min)))

print(subArrayRanges(a = [1, 2, 3]))
print(subArrayRanges(a = [1, 3, 3]))
print(subArrayRanges(a = [4, -2, -3, 4, 1]))