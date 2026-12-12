def maxWidthRamp(nums):
    n = len(nums)
    indices = sorted(range(n), key=lambda i: nums[i])

    ans = 0
    min_index = n

    for i in indices:
        ans = max(ans, i - min_index)
        min_index = min(min_index, i)

    return ans

print(maxWidthRamp(nums = [6, 0, 8, 2, 1, 5]))
print(maxWidthRamp(nums = [9, 8, 1, 0, 1, 9, 4, 0, 4, 1]))