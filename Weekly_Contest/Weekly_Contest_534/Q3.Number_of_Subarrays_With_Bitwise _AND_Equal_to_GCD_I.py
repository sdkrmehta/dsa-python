from math import gcd

def countSubarrays(nums):
    ans = 0
    prev = {}

    for num in nums:
        curr = {(num, num): 1}

        for (andval, gcdval), count in prev.items():
            newand = andval & num
            newgcd = gcd(gcdval, num)

            key = (newand, newgcd)
            curr[key] = curr.get(key, 0) + count

        for (andval, gcdval), count in curr.items():
            if andval == gcdval:
                ans += count

        prev = curr

    return ans

print(countSubarrays(nums = [2,6,3]))