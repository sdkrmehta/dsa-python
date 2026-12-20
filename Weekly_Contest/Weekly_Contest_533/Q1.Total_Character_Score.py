def calculateScore(word, chars, limits):
    count = {}

    for i in range(len(chars)):
        count[chars[i]] = limits[i]

    score = 0

    for ch in word:
        if ch in count and count[ch] > 0:
            score += 1
            count[ch] -= 1

    return score

print(calculateScore(word = "aabbc", chars = "abc", limits = [2,1,3]))
print(calculateScore(word = "leetcode", chars = "etc", limits = [2,1,2]))