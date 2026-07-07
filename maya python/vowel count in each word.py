s = input().lower()

words = s.split()
vowels = "aeiou"

for word in words:
    count = 0
    for ch in word:
        if ch in vowels:
            count += 1
    print(count, end=" ")
