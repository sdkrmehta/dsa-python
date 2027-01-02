def secondHighest(s):
    digit = set()

    for ch in s:
        if ch.isdigit():
            digit.add(ch)

    digits = sorted(digit, reverse = True)

    if len(digits) < 2:
        return -1
    
    return int(digits[1])

print(secondHighest(s = "dfa12321afd"))
print(secondHighest(s = "abc1111"))