x, a, b = map(int, input().split())

# Calculate total score
score = a * 1 + b * 2

if score >= x:
    print("Qualify")
else:
    print("Not Qualify")
