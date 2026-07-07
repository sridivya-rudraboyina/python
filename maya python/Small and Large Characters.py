s = input()

words = s.split()

for word in words:
    min_char = min(word)
    max_char = max(word)
    
    print(min_char, max_char, end=" ")
