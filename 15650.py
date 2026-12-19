n,m=map(int,input().split())
seq = []
def go(start): #현재위치를 start부터 n까지 채우면서 간다~!
    if len(seq)== m:
        print(*seq)
        return
    
    for x in range(start,n+1):
        seq.append(x)
        go(x+1)
        seq.pop()
go(1)