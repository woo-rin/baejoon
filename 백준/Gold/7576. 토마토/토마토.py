import sys
from collections import deque

def main():
    data = sys.stdin.buffer.read().split()
    M, N = int(data[0]), int(data[1])
    box = list(map(int, data[2:2 + M * N]))  # 2차원을 1차원으로 펼침

    q = deque(i for i, v in enumerate(box) if v == 1)
    unripe = box.count(0)
    if unripe == 0:
        print(0)
        return

    days = 0
    while q and unripe:
        days += 1
        for _ in range(len(q)):
            cur = q.popleft()
            y, x = divmod(cur, M)
            if x > 0 and box[cur - 1] == 0:
                box[cur - 1] = 1; unripe -= 1; q.append(cur - 1)
            if x < M - 1 and box[cur + 1] == 0:
                box[cur + 1] = 1; unripe -= 1; q.append(cur + 1)
            if y > 0 and box[cur - M] == 0:
                box[cur - M] = 1; unripe -= 1; q.append(cur - M)
            if y < N - 1 and box[cur + M] == 0:
                box[cur + M] = 1; unripe -= 1; q.append(cur + M)

    print(days if unripe == 0 else -1)

main()