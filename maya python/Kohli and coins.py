
x = int(input())

# If not divisible by 5, impossible
if x % 5 != 0:
    print(-1)
else:
    ten = x // 10
    rem = x % 10

    # if remainder is 5, we need one 5-coin
    if rem == 5:
        print(ten + 1)
    else:
        print(ten)
