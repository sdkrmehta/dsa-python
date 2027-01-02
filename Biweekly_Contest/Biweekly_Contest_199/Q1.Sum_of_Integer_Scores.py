def scoresSum(nums):
    digits = []

    for num in nums:
        digit = []
        while num > 0:
            digit.append(num % 10)
            num //= 10
        
        count = {}

        for d in digit:
            if d in count:
                count[d] += 1
            else:
                count[d] = 1

        for key, val in count.items():
            if val > 1:
                digits.append(key * val)

    return sum(digits)

print(scoresSum(nums = [121, 345, 777]))