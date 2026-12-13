def replaceDigits(s):
    ans = []

    for i in range(0, len(s) - 1, 2):
        chara = int(ord(s[i]))
        summ = chara + int(s[i + 1])
        ans.append(s[i])
        ans.append(chr(summ))

    if len(s) % 2 != 0:
        ans.append(s[-1])

    return "".join(ans)

print(replaceDigits(s = "a1c1e1"))
print(replaceDigits(s = "a1b2c3d4e"))