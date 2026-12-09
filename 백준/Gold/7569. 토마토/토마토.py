import sys
from collections import deque

def main():
    data = sys.stdin.buffer.read().split()
    M, N, H = int(data[0]), int(data[1]), int(data[2])
    box = list(map(int, data[3:3 + M * N * H]))  # 3차원을 1차원으로 펼침
    MN = M * N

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
            h, r = divmod(cur, MN)
            y, x = divmod(r, M)
            # 위, 아래, 앞, 뒤, 왼쪽, 오른쪽
            if x > 0 and box[cur - 1] == 0:
                box[cur - 1] = 1; unripe -= 1; q.append(cur - 1)
            if x < M - 1 and box[cur + 1] == 0:
                box[cur + 1] = 1; unripe -= 1; q.append(cur + 1)
            if y > 0 and box[cur - M] == 0:
                box[cur - M] = 1; unripe -= 1; q.append(cur - M)
            if y < N - 1 and box[cur + M] == 0:
                box[cur + M] = 1; unripe -= 1; q.append(cur + M)
            if h > 0 and box[cur - MN] == 0:
                box[cur - MN] = 1; unripe -= 1; q.append(cur - MN)
            if h < H - 1 and box[cur + MN] == 0:
                box[cur + MN] = 1; unripe -= 1; q.append(cur + MN)

    print(days if unripe == 0 else -1)

main()