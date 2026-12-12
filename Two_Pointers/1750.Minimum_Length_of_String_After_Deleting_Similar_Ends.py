def minimumLength(s):
    a = 0
    b = len(s) - 1

    while a < b:
        if s[a] != s[b]:
            break

        ch = s[a]

        while a <= b and s[a] == ch:
            a += 1

        while a <= b and s[b] == ch:
            b -= 1

    return b - a + 1     

print(minimumLength(s = "ca"))
print(minimumLength(s = "cabaabac"))
print(minimumLength(s = "aabccabba"))