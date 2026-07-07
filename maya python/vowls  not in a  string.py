s = input().strip().lower()

vowels = "aeiou"
s_set = set(s)

missing = []

for v in vowels:
    if v not in s_set:
        missing.append(v)

if len(missing) == 0:
    print(0)
else:
    print(" ".join(missing))
