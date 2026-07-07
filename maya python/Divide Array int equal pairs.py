n = int(input())
arr = list(map(int, input().split()))

freq = {}

# count frequency
for x in arr:
    freq[x] = freq.get(x, 0) + 1

# check all frequencies are even
for f in freq.values():
    if f % 2 != 0:
        print("false")
        break
else:
    print("true")
