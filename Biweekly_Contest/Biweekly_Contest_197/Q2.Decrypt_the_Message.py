def decryptMessage(s):
    ans = []

    for token in s.split():
        word, key = token.split('#')
        key = int(key) % 26
        decrypted = ""

        for ch in word:
            new_char = chr((ord(ch) - ord('a') - key) % 26 + ord('a'))
            decrypted += new_char

        ans.append(decrypted)

    return " ".join(ans)

print(decryptMessage(s = "abc#1"))