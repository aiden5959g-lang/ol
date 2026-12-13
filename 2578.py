board = [list(map(int,input().split())) for _ in range(5)]
calls=[]
for _ in range(5):
    calls+=list(map(int,input().split()))

pos={}
for r in range(5):
    for c in range(5):
        pos[board[r][c]] = (r,c)

marked = [[False]*5 for _ in range(5)]

def lines():
    ans=0
    return ans

for call in calls:
    r,c=pos[call]
    marked[r][c] = True
    if lines()>=3:
        print()