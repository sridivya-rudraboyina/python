s = input().lower()

words = s.split()
vowels = "aeiou"

count = 0

for word in words:
    i = 0
    j = len(word) - 1
    
    while i < j:
        if ((word[i] in vowels and word[j] not in vowels) or
            (word[i] not in vowels and word[j] in vowels)):
            count += 1
        i += 1
        j -= 1

print(count)
