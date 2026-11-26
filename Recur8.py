def RootK(X,K,N):
    if N==0:
        return 1
    t = RootK(X,K,N - 1)
    return t - (t - X / (a ** (K - 1)) ) / K