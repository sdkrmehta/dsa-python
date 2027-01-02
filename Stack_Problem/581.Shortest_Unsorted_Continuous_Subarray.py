def findUnsortedSubarray(nums):
    check = sorted(nums)

    minn = len(nums)
    maxx = 0

    j = 0
    k = len(nums) - 1

    for i in range(len(nums)):
        if nums[i] != check[j]:
            minn = i
            break
        j += 1

    for i in range(len(nums) - 1, -1, -1):
        if nums[i] != check[k]:
            maxx = i
            break
        k -= 1

    if maxx == 0:
        return 0

    return maxx - minn + 1

print(findUnsortedSubarray(nums = [2, 6, 4, 8, 10, 9, 15]))
print(findUnsortedSubarray(nums = [1, 2, 3, 4]))
print(findUnsortedSubarray(nums = [1])) 