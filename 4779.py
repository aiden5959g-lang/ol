import sys
def cantor(n):
    if n==0:
        return '-'
    part=cantor(n-1)
    return part+ " " *len(part) + part

try:
    while True:
        print(cantor(int(input())))
except:
    pass
