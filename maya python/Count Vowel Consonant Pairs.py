s = input().lower()

vowels = "aeiou"
count = 0

i = 0
j = len(s) - 1

while i < j:
    if ((s[i] in vowels and s[j].isalpha() and s[j] not in vowels) or
        (s[j] in vowels and s[i].isalpha() and s[i] not in vowels)):
        count += 1
    i += 1
    j -= 1

print(count)
