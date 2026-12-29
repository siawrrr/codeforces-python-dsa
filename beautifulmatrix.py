import sys
matrix= []
for i in range(5):
    rows= list(map(int, sys.stdin.readline().split()))
    matrix.append(rows)
initr=0
initc=0

for r in range(5):
    for c in range(5):
        if matrix[r][c]==1:
            initr= r
            initc= c
            break

operations= abs(initr-2)+ abs(initc-2)
sys.stdout.write(str(operations)+'\n')