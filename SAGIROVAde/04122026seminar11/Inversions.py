import random


class SegmentTree:
    def __init__(self, n):
        self.n = n
        self.tree = [0] * (2 * n)

    def update(self, idx, val):
        idx += self.n
        self.tree[idx] += val
        idx //= 2
        while idx > 0:
            self.tree[idx] = self.tree[2 * idx] + self.tree[2 * idx + 1]
            idx //= 2

    def query(self, left, right):
        if left > right:
            return 0
        res = 0
        left += self.n
        right += self.n
        while left <= right:
            if left % 2 == 1:
                res += self.tree[left]
                left += 1
            if right % 2 == 0:
                res += self.tree[right]
                right -= 1
            left //= 2
            right //= 2
        return res


def count_inversions(arr):
    if not arr:
        return 0

    sorted_unique = sorted(list(set(arr)))
    rank = {val: i for i, val in enumerate(sorted_unique)}
    n = len(sorted_unique)

    st = SegmentTree(n)
    inversions = 0

    for x in arr:
        r = rank[x]
        inversions += st.query(r + 1, n - 1)
        st.update(r, 1)

    return inversions


def brute_force_inversions(arr):
    inv = 0
    n = len(arr)
    for i in range(n):
        for j in range(i + 1, n):
            if arr[i] > arr[j]:
                inv += 1
    return inv


if __name__ == '__main__':
    arr = [random.randint(-50, 50) for _ in range(15)]

    res_seg_tree = count_inversions(arr)
    res_brute_force = brute_force_inversions(arr)

    print(f"Массив: {arr}")
    print(f"Дерево отрезков: {res_seg_tree}")
    print(f"Проверка O(n^2): {res_brute_force}")