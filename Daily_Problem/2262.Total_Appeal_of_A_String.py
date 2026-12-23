def appealSum(s):
    last = [0] * 26
    cur = ans = 0
    for i, ch in enumerate(s):
        c = ord(ch) - 97
        cur += i + 1 - last[c]
        ans += cur
        last[c] = i + 1
    return ans

print(appealSum(s = "abbca"))
print(appealSum(s = "code"))