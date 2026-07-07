n = int(input())
arr = list(map(int, input().split()))

freq = {}
good = 0

for i in range(n):
    key = arr[i] - i

    if key in freq:
        good += freq[key]
        freq[key] += 1
    else:
        freq[key] = 1

total = n * (n - 1) // 2
bad = total - good

print(bad)
