while True:
    l=list(map(int,input().split()))
    if l[0] == 0:
        break

    n=l[0]

    seq=[]
    def go(start):
        if len(seq)==6:
            print(*seq)
            return
        for i in range(start,n+1):
            seq.append(l[i])
            go(i+1)
            seq.pop()
    go(1)
    print()