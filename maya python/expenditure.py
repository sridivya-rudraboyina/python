x = int(input())  # total money
y = int(input())  # daily expenditure

# Total needed for 30 days
total = y * 30

if x >= total:
    print("YES")
else:
    print("NO")
