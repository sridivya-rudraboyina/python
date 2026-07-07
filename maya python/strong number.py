import math

t = int(input())

# Precompute factorials of digits 0-9
fact = [math.factorial(i) for i in range(10)]

for _ in range(t):
    n = int(input())
    temp = n
    total = 0

    while temp > 0:
        digit = temp % 10
        total += fact[digit]
        temp //= 10

    if total == n:
        print("Strong")
    else:
        print("Not Strong")
