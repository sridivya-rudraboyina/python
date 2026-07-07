n = int(input())

if n == 0:
    print("DEFICIENT")
else:
    total = 0

    for i in range(1, int(n ** 0.5) + 1):
        if n % i == 0:
            if i != n:
                total += i

            if i != 1 and i != n // i and n // i != n:
                total += n // i

    if total == n:
        print("PERFECT")
    elif total < n:
        print("DEFICIENT")
    else:
        print("ABUNDANT")
