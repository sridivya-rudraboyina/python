n = int(input())

last = n % 10

# Find first digit
first = n
while first >= 10:
    first //= 10

result = first + last

print(result)
