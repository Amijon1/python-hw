def Fib2(N):
    if N == 1 or N == 2:
        return 1
    else:
        return Fib2(N - 2) + Fib2(N - 1)
n1 = int(input())           
n2 = int(input())           
n3 = int(input())           
n4 = int(input())           
n5 = int(input())    
print(Fib2(n1))
print(Fib2(n2))
print(Fib2(n3))
print(Fib2(n4))
print(Fib2(n5))