def countValidStrings(n, k):
    MOD = 10**9 + 7
    first = min(n, k)
    rem = max(0, n - k)
    ans = pow(26, first, MOD) * pow(25, rem, MOD)
    return ans % MOD

print(countValidStrings(n = 3, k = 1))