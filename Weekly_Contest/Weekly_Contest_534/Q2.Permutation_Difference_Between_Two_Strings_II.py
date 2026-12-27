from collections import defaultdict

def findPermutationDifference(s, t):
    pos_s = defaultdict(list)
    pos_t = defaultdict(list)

    for i in range(len(s)):
        pos_s[s[i]].append(i)
        pos_t[t[i]].append(i)

    ans = 0

    for ch in pos_s:
        for i, j in zip(pos_s[ch], pos_t[ch]):
            ans += abs(i - j)

    return ans

print(findPermutationDifference(s = "abc", t = "bac"))