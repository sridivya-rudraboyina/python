n, m = map(int, input().split())

online = n * 0.9

if online < m:
    print("ONLINE")
elif online > m:
    print("DINING")
else:
    print("EITHER")
