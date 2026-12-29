import sys


def maxim(num, k):
    windowsum = sum(num[:k])
    best = windowsum

    for right in range(k, len(num)):
        windowsum += num[right]
        windowsum -= num[right - k]
        best = max(best, windowsum)
    return best


def main():
    data = sys.stdin.read().split()
    if not data:
        return
    n = int(data[0])
    k = int(data[1])
    nums = list(map(int, data[2 : 2 + n]))

    result = maxim(nums, k)
    sys.stdout.write(str(result) + '\n')


if __name__ == "__main__":
    main()
