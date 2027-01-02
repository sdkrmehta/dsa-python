def longestValidSubarray(nums):
    long = 0

    for i in range(len(nums)):
        total = 0
        sett = set()

        for j in range(i, len(nums)):
            total += nums[j]
            sett.add(nums[j])

            n = j - i + 1

            if total % n == 0:
                avg = total // n

                if avg not in sett:
                    long = max(long, n)

    return long

print(longestValidSubarray(nums = [1, 3, 8]))
print(longestValidSubarray(nums = [2, 1, 3, 2]))