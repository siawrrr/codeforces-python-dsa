import sys

data = sys.stdin.read().split()
n = int(data[0])
L = int(data[1])
a = list(map(int, data[2:]))
a.sort()

count = 0
left = 0
right = n - 1
while left <= right:
    if a[left] + a[right] <= L:
        left += 1
    right -= 1
    count += 1

sys.stdout.write(str(count) + '\n')
