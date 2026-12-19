n,m=map(int,input().split())
seq = []
used = [False] * (n+1)
def go():
    if len(seq)== m:
        print(*seq)
        return
    
    for x in range(1,n+1):
        if not used[x]:

            used[x]=True
            seq.append(x)
            go()
            seq.pop()
            used[x] = False
go()
