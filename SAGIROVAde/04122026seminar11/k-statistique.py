'''Persistent Segment Tree - Type of Segment Tree'''
import sys
import random

sys.setrecursionlimit(2000000)

left = [0]
right = [0]
cnt = [0]


def update(prev, l, r, pos):
    curr = len(cnt)
    left.append(left[prev])
    right.append(right[prev])
    cnt.append(cnt[prev] + 1)

    if l != r:
        mid = (l + r) // 2
        if pos <= mid:
            left[curr] = update(left[prev], l, mid, pos)
        else:
            right[curr] = update(right[prev], mid + 1, r, pos)
    return curr


def query(u, v, l, r, k):
    if l == r:
        return l
    mid = (l + r) // 2
    left_count = cnt[left[v]] - cnt[left[u]]
    if k <= left_count:
        return query(left[u], left[v], l, mid, k)
    else:
        return query(right[u], right[v], mid + 1, r, k - left_count)


def solve():
    n = 10
    A = [random.randint(1, 100) for _ in range(n)]

    sorted_unique = sorted(list(set(A)))
    rank = {val: i + 1 for i, val in enumerate(sorted_unique)}
    m = len(sorted_unique)

    roots = [0] * (n + 1)
    for i in range(1, n + 1):
        roots[i] = update(roots[i - 1], 1, m, rank[A[i - 1]])

    a = 2
    b = 7
    k = 3

    u = roots[a - 1]
    v = roots[b]

    compressed_ans = query(u, v, 1, m, k)
    ans = sorted_unique[compressed_ans - 1]

    print(f"Массив: {A}")
    print(f"Отрезок [{a}, {b}]: {A[a - 1:b]}")

    sub_array = sorted(A[a - 1:b])
    brute_force_ans = sub_array[k - 1]

    print(f"{k}-я порядковая статистика (PST): {ans}")
    print(f"brute sort(): {brute_force_ans}")


if __name__ == '__main__':
    solve()