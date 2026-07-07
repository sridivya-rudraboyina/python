n = int(input())

# Read array elements
arr = list(map(int, input().split()))

# Read element to search
x = int(input())

# Check presence
if x in arr:
    print("True")
else:
    print("False")
