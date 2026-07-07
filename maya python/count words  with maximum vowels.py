s = input().strip().lower()
words = s.split()

vowels = set("aeiou")
counts = []

for word in words:
    c = 0
    for ch in word:
        if ch in vowels:
            c += 1
    counts.append(c)

max_vowels = max(counts)
print(counts.count(max_vowels))
