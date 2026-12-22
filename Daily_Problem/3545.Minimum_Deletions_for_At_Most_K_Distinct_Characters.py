from collections import Counter
def minDeletion(s, k):
    f = sorted(Counter(s).values())
    remove = max(0, len(f) - k)
    return sum(f[:remove])

print(minDeletion(s = "abc", k = 2))
print(minDeletion(s = "aabb", k = 2))
print(minDeletion(s = "yyyzz", k = 1))