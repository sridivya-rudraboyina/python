s = input().strip()

words = s.split()

# reverse each word
rev_words = [word[::-1] for word in words]

# reverse the order of words
rev_words = rev_words[::-1]

print(" ".join(rev_words))
