import sys

t = int(sys.stdin.readline())

for _ in range(t):             
    search = []
    for _ in range(10):       
        row = sys.stdin.readline().strip()
        search.append(row)

    mark = 0
    for r in range(10):
        for c in range(10):
            if search[r][c] == "X":
                if r == 0 or r == 9 or c == 0 or c == 9:
                    mark += 1   # Outermost border (ring 1)
                elif r == 1 or r == 8 or c == 1 or c == 8:
                    mark += 2   # Ring 2
                elif r == 2 or r == 7 or c == 2 or c == 7:
                    mark += 3   # Ring 3
                elif r == 3 or r == 6 or c == 3 or c == 6:
                    mark += 4   # Ring 4
                else:
                    mark += 5   

    sys.stdout.write(str(mark) + "\n")