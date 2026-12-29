import sys
data = sys.stdin.read().split()
n = int(data[0])
L = int(data[1])
a = list(map(int, data[2:]))
best= float('inf')
required= len(set(a))
left=0
count={}
for right in range(n):
    while len(count)==required:
        if a[right] in count:
            count[a[right]]+=1
        else:
            count[a[right]]=1
        best= min(best, right-left+1)
        count[a[left]]-=1
        if count[a[left]]==0:
            del count[a[left]]
        left+=1
sys.stdout.write(str(best)+'\n')
