a = [1, 1, 2, 2, 2, 3, 1, 1, 4, 4, 4, 4]
k = 0
for i in range(len(a)):
    if a[i - k] == a[i - k - 1]:
        a.pop(i - k)
        k += 1

print(a)