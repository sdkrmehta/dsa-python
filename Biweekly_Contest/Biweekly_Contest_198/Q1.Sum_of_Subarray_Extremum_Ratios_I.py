def extremumRatioSum(nums):
    total = 0.0

    for i in range(len(nums)):
        maxx = nums[i]
        minn = nums[i]

        for j in range(i, len(nums)):
            if nums[j] > maxx:
                maxx = nums[j]
            if nums[j] < minn:
                minn = nums[j]
            total += maxx / minn

    return total

print(extremumRatioSum(nums = [6, 6, 6, 6, 6]))
print(extremumRatioSum(nums = [1, 3, 2]))
print(extremumRatioSum(nums = [3, 7]))