# Read number of elements
n = int(input())

# Read array elements
arr = list(map(int, input().split()))

# Initialize index
last_index = -1

# Traverse array
for i in range(n):
    if arr[i] % 2 != 0:
        last_index = i

# Print result
print(last_index)
