import math

def maximumPowerValue(n):
    MOD = 10**9 + 7

    if n <= 1:
        return 1

    l = 1
    r = n - 1

    while l <= r:
        x = (l + r) // 2

        if (n - x - 1)*math.log1p(1 / x) >= math.log(x):
            l = x + 1
        else:
            r = x - 1

    x = l
    y = n - x

    return pow(x, y, MOD)

print(maximumPowerValue(n = 5))
print(maximumPowerValue(n = 1))