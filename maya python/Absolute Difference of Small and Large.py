s = input()

words = s.split()

for word in words:
    min_char = min(word)
    max_char = max(word)
    
    diff = abs(ord(max_char) - ord(min_char))
    
    print(diff, end=" ")
