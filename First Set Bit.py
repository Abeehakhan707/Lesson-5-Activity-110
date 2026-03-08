num = int(input("Enter number: "))

position = 1

while (num & 1) == 0:
    num = num >> 1
    position += 1

print("Position of the first set bit:", position)