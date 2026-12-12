def isPalindrome(s):
    s = s.lower()
    string = []

    for char in s:
        if ord(char) <= 122 and ord(char) >= 97:
            string.append(char)
        elif ord(char) <= 57 and ord(char) >= 48:
            string.append(char)
            
    a = 0
    b = len(string) - 1

    while b >= 0:
        if string[a] != string[b]:
            return False
        else:
            b -= 1
            a += 1

    return True

print(isPalindrome(s = "A man, a plan, a canal: Panama"))
print(isPalindrome(s = "race a car"))
print(isPalindrome(s = " "))
print(isPalindrome(s = "0P"))