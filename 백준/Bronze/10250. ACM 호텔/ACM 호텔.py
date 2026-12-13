import sys

input = sys.stdin.readline
T = int(input())
out = []
for _ in range(T):
    H, W, N = map(int, input().split())
    floor = (N - 1) % H + 1   # 몇 층인지
    room = (N - 1) // H + 1   # 엘리베이터에서 몇 번째 방인지
    out.append(str(floor * 100 + room))
print("\n".join(out))