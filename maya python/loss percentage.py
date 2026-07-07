cp, sp = map(int, input().split())

# Calculate loss percentage
loss_percent = ((cp - sp) / cp) * 100

# Output (2 decimal places)
print(f"{loss_percent:.2f}")
