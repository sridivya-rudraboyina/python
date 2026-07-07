n = int(input())
arr = list(map(int, input().split()))

freq = {}

# count frequency
for x in arr:
    freq[x] = freq.get(x, 0) + 1

seen = set()

# check uniqueness of frequencies
for f in freq.values():
    if f in seen:
        print("false")
        break
    seen.add(f)
else:
    print("true")
