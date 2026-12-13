import sys
input =  sys.stdin.readline
n,m=map(int,input().split())
b=[input().strip() for _ in range(n)]
best=64
for top in (range(n-7)):
    for left in (range(m-7)):
        cnt=0
        for r in range(8):
            for c in range(8):
                if (r+c)%2==0:
                    want='W'
                else:
                    want='B'
                if b[top+r][left+c]!=want:
                    cnt+=1
        best=min(best,cnt,64-cnt)
print(best)