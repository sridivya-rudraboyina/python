ch = input().strip()

# Convert to lowercase
ch = ch.lower()

if ch in ['a', 'e', 'i', 'o', 'u']:
    print("VOWEL")
else:
    print("CONSONANT")
