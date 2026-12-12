def minPairSum(nums):
    nums.sort()

    a = 0
    b = len(nums) - 1
    ans = []

    while a < b:
        ans.append(nums[a] + nums[b])
        a += 1
        b -= 1

    return max(ans)

print(minPairSum(nums = [3, 5, 2, 3]))
print(minPairSum(nums = [3, 5, 4, 2, 4, 6]))