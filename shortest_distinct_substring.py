import sys

data = sys.stdin.read().split()
n = int(data[0])
s = data[1]

required = len(set(s))
left = 0
best = float('inf')
count = {}

for right in range(n):
    char = s[right]
    count[char] = count.get(char, 0) + 1

    while len(count) == required:
        best = min(best, right - left + 1)
        count[s[left]] -= 1
        if count[s[left]] == 0:
            del count[s[left]]
        left += 1

sys.stdout.write(str(best) + '\n')