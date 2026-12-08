import sys


def solve():
    input_data = sys.stdin.read().split()
    if not input_data:
        return

    idx = 0
    n = int(input_data[idx])
    idx += 1

    tree = [0] * (2 * n)

    for i in range(n):
        val = int(input_data[idx])
        idx += 1
        if val == 0:
            tree[n + i] = 1

    for i in range(n - 1, 0, -1):
        tree[i] = tree[2 * i] + tree[2 * i + 1]

    m = int(input_data[idx])
    idx += 1

    results = []

    for _ in range(m):
        l = int(input_data[idx]) - 1
        r = int(input_data[idx + 1]) - 1
        k = int(input_data[idx + 2])
        idx += 3

        left = l
        right = r
        ans = -1

        while left <= right:
            mid = (left + right) // 2

            ql = l + n
            qr = mid + 1 + n
            zeros_cnt = 0

            while ql < qr:
                if ql % 2 == 1:
                    zeros_cnt += tree[ql]
                    ql += 1
                if qr % 2 == 1:
                    qr -= 1
                    zeros_cnt += tree[qr]
                ql //= 2
                qr //= 2

            if zeros_cnt >= k:
                ans = mid
                right = mid - 1
            else:
                left = mid + 1

        if ans != -1:
            results.append(str(ans + 1))
        else:
            results.append("-1")

    print(' '.join(results))


if __name__ == '__main__':
    solve()