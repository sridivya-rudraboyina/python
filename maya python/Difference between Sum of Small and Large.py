s = input()

words = s.split()
total = 0

for word in words:
    letters = [ch for ch in word if ch.isalpha()]
    
    if letters:
        min_char = min(letters)
        max_char = max(letters)
        
        total += ord(max_char) - ord(min_char)

print(total)
