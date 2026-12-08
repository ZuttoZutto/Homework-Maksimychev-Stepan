import sys
import math


def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return

    idx = 0
    n = int(input_data[idx])
    idx += 1

    tree = [0] * (2 * n)

    for i in range(n):
        tree[n + i] = int(input_data[idx])
        idx += 1

    for i in range(n - 1, 0, -1):
        tree[i] = math.gcd(tree[2 * i], tree[2 * i + 1])

    k = int(input_data[idx])
    idx += 1

    results = []

    for _ in range(k):
        l = int(input_data[idx]) - 1 + n
        r = int(input_data[idx + 1]) + n
        idx += 2

        res = 0
        while l < r:
            if l % 2 == 1:
                res = math.gcd(res, tree[l])
                l += 1
            if r % 2 == 1:
                r -= 1
                res = math.gcd(res, tree[r])
            l //= 2
            r //= 2

        results.append(str(res))

    print(' '.join(results))


if __name__ == '__main__':
    solve()