import sys

data = sys.stdin.read().split()
t = int(data[0])

for i in range(1, t + 1):
    s = data[i]
    count = {'1': 0, '2': 0, '3': 0}
    left = 0
    best = float('inf')

    for right in range(len(s)):
        count[s[right]] += 1

        while count['1'] > 0 and count['2'] > 0 and count['3'] > 0:
            best = min(best, right - left + 1)
            count[s[left]] -= 1
            left += 1

    if best == float('inf'):
        sys.stdout.write('0\n')
    else:
        sys.stdout.write(str(best) + '\n')