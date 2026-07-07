ch = input().strip()

# Convert to lowercase
ch = ch.lower()

if ch in "aeiou":
    print("VOWEL")
else:
    print("CONSONANT")
