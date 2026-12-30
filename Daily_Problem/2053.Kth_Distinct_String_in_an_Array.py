def kthDistinct(arr, k):
    ans = []
    visited = set()

    for char in arr:
        if char in ans and char not in visited:
            ans.remove(char)
            visited.add(char)
        if char not in ans and char in visited:
            pass
        else:
            ans.append(char)
    
    if len(ans) >= k:
        return ans[k - 1]
    
    return ""

print(kthDistinct(arr = ["d", "b", "c", "b", "c", "a"], k = 2))
print(kthDistinct(arr = ["aaa", "aa", "a"], k = 1))
print(kthDistinct(arr = ["a", "b", "a"], k = 3))