# Codeforces & DSA Practice in Python

My Python 3 / PyPy 3 solutions while working through core competitive programming and DSA patterns step by step.

## Solutions & Patterns

| File | Problem / Task | Pattern | Complexity | Status |
| :--- | :--- | :--- | :--- | :--- |
| [watermelon.py](./watermelon.py) | [4A — Watermelon](https://codeforces.com/problemset/problem/4/A) | Math / Parity & edge case | O(1) time, O(1) space | Accepted |
| [beautifulmatrix.py](./beautifulmatrix.py) | [263A — Beautiful Matrix](https://codeforces.com/problemset/problem/263/A) | 2D Grid / Manhattan distance | O(1) time, O(1) space | Accepted |
| [wordonthepaper.py](./wordonthepaper.py) | [1850C — Word on the Paper](https://codeforces.com/problemset/problem/1850/C) | 2D Grid / Column string scan | O(1) per test case | Saved (verify) |
| [target.py](./target.py) | [1873C — Target Practice](https://codeforces.com/problemset/problem/1873/C) | 2D Grid / Ring scoring | O(1) per test case | Saved (verify) |
| [talesofasort.py](./talesofasort.py) | [1856A — Tales of a Sort](https://codeforces.com/problemset/problem/1856/A) | Arrays / Sorted check | — | In progress (stub) |
| [381A.py](./381A.py) | [381A — Sereja and Dima](https://codeforces.com/problemset/problem/381/A) | Two Pointers / Greedy | O(n) time, O(n) space | Done |
| [ternary.py](./ternary.py) | [1354B — Ternary String](https://codeforces.com/problemset/problem/1354/B) | Sliding Window (all 3 chars) | O(\|s\|) time, O(1) space | Done |
| [binarysearch.py](./binarysearch.py) | Shortest substring with all distinct chars | Sliding Window (variable) | O(n) time, O(distinct) space | Done (rename later) |
| [slidingwindow.py](./slidingwindow.py) | Max sum subarray of fixed size `k` | Sliding Window (fixed) | O(n) time, O(n) space | Done |
| [prac1.py](./prac1.py) | Min pairs with sum <= `L` (boats/ferris wheel) | Two Pointers / Greedy | O(n) as written; O(n log n) with sort | Check sorting |
| [prac2.py](./prac2.py) | Shortest subarray with all distinct elements | Sliding Window (variable) | O(n) time once fixed | Buggy draft |

## Notes
- `binarysearch.py` currently holds a variable-size sliding window solution (resembles Codeforces 701C — They Are Everywhere).
- `prac1.py` assumes input `a` is already sorted; add `a.sort()` if testing unsorted arrays.
- `prac2.py` needs the `count[a[right]]` increment moved above the `while len(count) == required:` loop.

## Running Locally
Save sample input in `input.txt` (ignored by Git) and run:

    python3 filename.py < input.txt
