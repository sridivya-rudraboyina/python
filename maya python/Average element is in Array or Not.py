# Read number of elements
n = int(input())

# Read array elements
arr = list(map(int, input().split()))

# Calculate integer average
avg = sum(arr) // n

# Check if average exists in array
if avg in arr:
    print("True")
else:
    print("False")
