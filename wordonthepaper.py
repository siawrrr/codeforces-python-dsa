import sys

t = int(sys.stdin.readline())

for _ in range(t):
    search = []
    for _ in range(8):
        row = sys.stdin.readline().strip()
        search.append(row)

    word = ""
    for r in range(8):
        for c in range(8):
            if search[r][c] != ".":
                word += search[r][c]
                break

    sys.stdout.write(word + "\n")