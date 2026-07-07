s = input()

words = s.split()

first_word = words[0]
last_word = words[-1]

min_char = min(first_word)
max_char = max(last_word)

print(min_char, max_char)
