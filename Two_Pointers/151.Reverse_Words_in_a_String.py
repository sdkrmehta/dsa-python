def reverseWords(s):
    s = s.split(" ")
    ans = []

    for char in s:
        if char.isalnum():
            ans.append(char)

    a = 0
    b = len(ans) - 1

    while a < b:
        ans[a], ans[b] = ans[b], ans[a]
        a += 1
        b -= 1

    return " ".join(ans)

print(reverseWords(s = "the sky is blue"))
print(reverseWords(s = "  hello world  "))
print(reverseWords(s = "a good   example"))