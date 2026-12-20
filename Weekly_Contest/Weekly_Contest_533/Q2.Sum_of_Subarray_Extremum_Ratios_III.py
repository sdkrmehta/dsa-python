def extremumRatioSum(nums):
    total = 0
    count = 0
    prev = None

    for num in nums:
        if num == prev:
            count += 1
        else:
            count = 1

        total += count
        prev = num

    return total

print(extremumRatioSum(nums = [2, 2, 5]))
print(extremumRatioSum(nums = [4, 8]))