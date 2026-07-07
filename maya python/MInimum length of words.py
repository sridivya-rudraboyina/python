s = input().strip()

words = s.split()
min_len = min(len(word) for word in words)

print(min_len)
