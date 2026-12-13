def countPairs(nums, d):
    count = {}
    total = 0

    digit_sums = [sum(int(c) for c in str(abs(num))) for num in nums]

    for i, digit_sum in enumerate(digit_sums):
        if i - d >= 0:
            old_sum = digit_sums[i - d]
            count[old_sum] = count.get(old_sum, 0) + 1

        total += count.get(digit_sum, 0)

    return total

print(countPairs(nums = [12,21,30,3], d = 1))
print(countPairs(nums = [13,23,5,31], d = 2))


# TLE

# def countPairs(nums, d):
#         digits = []

#         for num in nums:
#             digit = []
#             while num > 0:
#                 digit.append(num % 10)
#                 num //= 10
#             digit.reverse()
#             digits.append(digit)

#         summ = []

#         for i in range(len(digits)):
#              summ.append(sum(digits[i]))

#         count = 0
        
#         for i in range(len(summ)):
#             for j in range(len(summ)):
#                 if summ[i] == summ[j] and j - i >= d:
#                     count += 1                    

#         return count