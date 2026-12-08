import sys


class Fenwick2D:
    def __init__(self, n):
        self.n = n
        self.tree = [[0] * (n + 1) for _ in range(n + 1)]
        self.vals = [[0] * n for _ in range(n)]

    def add(self, x, y, delta):
        n = self.n
        tree = self.tree
        i = x
        while i <= n:
            j = y
            row = tree[i]
            while j <= n:
                row[j] += delta
                j += j & -j
            i += i & -i

    def query(self, x, y):
        tree = self.tree
        res = 0
        i = x
        while i > 0:
            j = y
            row = tree[i]
            while j > 0:
                res += row[j]
                j -= j & -j
            i -= i & -i
        return res

    def set(self, x, y, num):
        delta = num - self.vals[x][y]
        self.vals[x][y] = num
        self.add(x + 1, y + 1, delta)

    def get_sum(self, x1, y1, x2, y2):
        return self.query(x2 + 1, y2 + 1) - self.query(x1, y2 + 1) - self.query(x2 + 1, y1) + self.query(x1, y1)


def solve():
    data = sys.stdin.read().split()
    if not data:
        return

    idx = 0
    t = int(data[idx])
    idx += 1

    out = []

    for _ in range(t):
        n = int(data[idx])
        idx += 1
        fw = Fenwick2D(n)

        while idx < len(data):
            cmd = data[idx]
            idx += 1

            if cmd == 'END':
                out.append("")
                break
            elif cmd == 'SET':
                x = int(data[idx])
                y = int(data[idx + 1])
                num = int(data[idx + 2])
                idx += 3
                fw.set(x, y, num)
            elif cmd == 'SUM':
                x1 = int(data[idx])
                y1 = int(data[idx + 1])
                x2 = int(data[idx + 2])
                y2 = int(data[idx + 3])
                idx += 4
                out.append(str(fw.get_sum(x1, y1, x2, y2)))

    print('\n'.join(out))


if __name__ == '__main__':
    solve()