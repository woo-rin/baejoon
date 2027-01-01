import sys
input = sys.stdin.readline

n, m = map(int, input().split())
nums = list(map(int, input().split()))

prefix = [0] * (n + 1)
for i in range(n):
    prefix[i + 1] = prefix[i] + nums[i]

out = []
for _ in range(m):
    i, j = map(int, input().split())
    out.append(prefix[j] - prefix[i - 1])

print("\n".join(map(str, out)))