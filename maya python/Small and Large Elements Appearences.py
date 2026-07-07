s = input()

filtered = [ch for ch in s if ch.isalnum()]

min_char = min(filtered)
max_char = max(filtered)

min_count = filtered.count(min_char)
max_count = filtered.count(max_char)

print(min_char, min_count, max_char, max_count)
