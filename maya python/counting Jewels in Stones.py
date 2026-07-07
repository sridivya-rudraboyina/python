jewels = input().strip()
stones = input().strip()

jset = set(jewels)
count = 0

for ch in stones:
    if ch in jset:
        count += 1

print(count)
