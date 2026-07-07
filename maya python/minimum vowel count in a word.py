s = input().lower()

words = s.split()
vowels = "aeiou"

min_count = float('inf')

for word in words:
    count = 0
    for ch in word:
        if ch in vowels:
            count += 1
    min_count = min(min_count, count)

print(min_count)
