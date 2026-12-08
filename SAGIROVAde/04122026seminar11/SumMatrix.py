import sys


def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return

    idx = 0
    n = int(input_data[idx])
    m = int(input_data[idx + 1])
    k = int(input_data[idx + 2])
    idx += 3

    tree = [[0] * (m + 1) for _ in range(n + 1)]

    def add(x, y, val):
        i = x
        while i <= n:
            j = y
            while j <= m:
                tree[i][j] += val
                j += j & -j
            i += i & -i

    for i in range(1, n + 1):
        for j in range(1, m + 1):
            val = int(input_data[idx])
            idx += 1
            add(i, j, val)

    def query(x, y):
        res = 0
        i = x
        while i > 0:
            j = y
            while j > 0:
                res += tree[i][j]
                j -= j & -j
            i -= i & -i
        return res

    out = []
    for _ in range(k):
        x1 = int(input_data[idx])
        y1 = int(input_data[idx + 1])
        x2 = int(input_data[idx + 2])
        y2 = int(input_data[idx + 3])
        idx += 4

        ans = query(x2, y2) - query(x1 - 1, y2) - query(x2, y1 - 1) + query(x1 - 1, y1 - 1)
        out.append(str(ans))

    sys.stdout.write('\n'.join(out))


if __name__ == '__main__':
    solve()