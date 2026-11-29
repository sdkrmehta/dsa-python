def findMirrorException(nums):
    sett = set(nums)

    for num in nums:
        sev = int(str(num)[::-1])

        if sev not in sett:
            return num

    return -1

print(findMirrorException(nums = [19, 18, 18, 18, 91]))