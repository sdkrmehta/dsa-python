def maxLevel(x, fastRate, slowRate, t):
    while x < 100:
        if x < 70:
            required = fastRate

        else:
            required = slowRate

        if t < required:
            break

        t  -= required
        x += 1

    return x

print(maxLevel(x = 68, fastRate = 2, slowRate = 5, t = 9))