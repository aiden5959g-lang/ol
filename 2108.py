import sys
input =  sys.stdin.readline
n=int(input())
arr=sorted(int(input()) for _ in range(n))

cnt=[0] * 8001
for a in arr:
    cnt[a+4000]+=1
target=max(cnt)
flag = True
for i in range(8001):
    if cnt[i] == target:
        realnum=i-4000
        if flag==True:
            flag=False
        else:
            break



print(round(sum(arr)/n))
print(arr[n//2])
print(realnum)
print(arr[-1]-arr[0])