n = [45, 12, 89, 34, 89, 67, 23]
a = sorted(n)
b = list(dict.fromkeys(a))
print(b[-2])