n=int(input())
paper=[list(map(int,input().split()))for _ in range(n)]
white = blue = 0

def cut(r,c,size):
    global white,blue

    color=paper[r][c]
    flag=True
    for i in range(r,r+size):
        for j in range(c,c+size):
            if color !=paper[i][j]:
                flag = False
    if flag==True:
        if color == 0:
            white+=1
        else:
            blue+=1
        return 
    half=size//2
    cut(r,c,half)
    cut(r+half,c,half)
    cut(r,c+half,half)
    cut(r+half,c+half,half)
cut(0,0,n)
print(white)
print(blue)
