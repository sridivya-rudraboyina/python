x, y, p = map(int, input().split())

if (x + y) % 2 != 0:
    print("NO")
elif (y - x) % (2 * p) == 0:
    print("YES")
else:
    print("NO")
