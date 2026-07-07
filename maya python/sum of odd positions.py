# Read number of elements
n = int(input())

# Read array elements
arr = list(map(int, input().split()))

# Sum of elements at odd indices
odd_index_sum = 0

for i in range(n):
    if i % 2 == 1:
        odd_index_sum += arr[i]

# Print result
print(odd_index_sum)
