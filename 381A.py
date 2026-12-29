import sys
data=sys.stdin.read().split()
n= int(data[0])
cards= list(map(int, data[1:]))
sere=0
dim=0
left=0
right=n-1
sere_turn= True
while left<=right:
    if cards[left]>cards[right]:
        picked=cards[left]
        left+=1
    else:
        picked=cards[right]
        right-=1

    if sere_turn:
        sere+=picked
    else:
        dim+=picked
    sere_turn= not sere_turn

sys.stdout.write(str(sere)+ ' '+ str(dim)+ '\n')
    

    



