def numSubseq(nums, target):
    MOD = 10**9 + 7
    nums.sort()

    left = 0
    right = len(nums) - 1

    power = [1] * len(nums)

    for i in range(1, len(nums)):
        power[i] = (power[i - 1] * 2) % MOD

    ans = 0

    while left <= right:
        if nums[left] + nums[right] <= target:
            ans += power[right - left]
            left += 1
        else:
            right -= 1

    return ans % MOD

print(numSubseq(nums = [3, 5, 6, 7], target = 9))
print(numSubseq(nums = [3, 3, 6, 8], target = 10))
print(numSubseq(nums = [2, 3, 3, 4, 6, 7], target = 12))