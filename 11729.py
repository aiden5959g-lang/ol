
ans = []
def hanoi(n,start,mid,end):
    if n==0:
        return 
    hanoi(n-1,start,end,mid)

    ans.append((start,end))
    hanoi(n-1,mid,start,end)

n=int(input())

hanoi(n,1,2,3)
print(len(ans))
for pp in ans:
    print(*pp)