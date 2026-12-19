def countSubarrays(nums):
    return len(nums) - len(set(nums))

print(countSubarrays(nums = [1, 2, 1, 2, 1]))
print(countSubarrays(nums = [2, 2, 2]))
print(countSubarrays(nums = [1, 2, 3]))