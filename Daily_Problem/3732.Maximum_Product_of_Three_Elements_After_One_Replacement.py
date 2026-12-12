def maxProduct(nums):
    a = b = 0
    for x in map(abs, nums):
        if x > a:
            a, b = x, a
        elif x > b:
            b = x
    return a * b * 10**5

print(maxProduct(nums = [-5, 7, 0]))
print(maxProduct(nums = [-4, -2, -1, -3]))
print(maxProduct(nums = [0, 10, 0]))