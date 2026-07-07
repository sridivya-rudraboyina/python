s = input().strip().lower()

vowels = set("aeiou")
count = 0

for ch in s:
    if ch in vowels:
        count += 1

print(count)
