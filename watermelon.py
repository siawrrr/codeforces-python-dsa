import sys
data= sys.stdin.read().split()
w= int(data[0])
if w%2==0 and w>=4:
    sys.stdout.write('YES\n')
else:
    sys.stdout.write('NO\n')
