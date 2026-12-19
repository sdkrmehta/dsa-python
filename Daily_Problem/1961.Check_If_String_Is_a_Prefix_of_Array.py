def isPrefixString(s, words):
    i = 0
    for word in words:
        if not s.startswith(word, i):
            return False
        i += len(word)
        if i == len(s):
            return True

    return False

print(isPrefixString(s = "iloveleetcode", words = ["i", "love", "leetcode", "apples"]))
print(isPrefixString(s = "iloveleetcode", words = ["apples", "i", "love", "leetcode"]))