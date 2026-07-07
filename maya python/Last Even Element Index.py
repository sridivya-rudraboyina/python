# Read number of elements
n = int(input())

# Read array elements
arr = list(map(int, input().split()))

# Traverse from end to find last even index
for i in range(n-1, -1, -1):
    if arr[i] % 2 == 0:
        print(i)
        break
