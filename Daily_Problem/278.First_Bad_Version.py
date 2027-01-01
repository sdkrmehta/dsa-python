def isBadVersion(version):
    return version >= bad

def firstBadVersion(n):
    left = 0
    right = n
    ans = 0

    while left < right:
        mid = (left + right) // 2
        if isBadVersion(mid):
            right = mid
        else:
            left = mid + 1
    
    return left 

bad = 4
print(firstBadVersion(n = 5))

bad = 1
print(firstBadVersion(n = 1))