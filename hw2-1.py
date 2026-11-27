def t(n, d=2):
    if d * d > n:
        return "YES"
    if n % d == 0:
        return False
    return t(n, d + 1)
n = int(input())
print(t(n))