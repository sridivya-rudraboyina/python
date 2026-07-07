ch = input().strip().upper()

colors = {
    'V': "Violet",
    'I': "Indigo",
    'B': "Blue",
    'G': "Green",
    'Y': "Yellow",
    'O': "Orange",
    'R': "Red"
}

print(colors.get(ch, -1))
