def removeDuplicates(nums):
    a = 0
    b = 0

    while b < len(nums):
        if nums[a] != nums[b]:
            a += 1
            nums[a] = nums[b]
            b += 1
        elif nums[a] == nums[b]:
            b += 1

    return a + 1

print(removeDuplicates(nums = [1, 1, 2]))
print(removeDuplicates(nums = [0, 0, 1, 1, 1, 2, 2, 3, 3, 4]))
