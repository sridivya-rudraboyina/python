n = int(input())

visited = set()

while n != 1 and n != 7 and n not in visited:
    visited.add(n)
    
    s = 0
    while n > 0:
        digit = n % 10
        s += digit * digit
        n //= 10
    
    n = s

if n == 1 or n == 7:
    print(True)
else:
    print(False)
