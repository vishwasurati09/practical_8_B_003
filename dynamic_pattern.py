# Dynamic Pattern Program

symbol = input("Enter a symbol: ")
rows = int(input("Enter number of rows: "))

print("\nHalf Pyramid Pattern:\n")

for i in range(1, rows + 1):
    for j in range(i):
        print(symbol, end=" ")
    print()

print("\nFull Pyramid Pattern:\n")

for i in range(1, rows + 1):
    for j in range(rows - i):
        print(" ", end="")
    for j in range(2 * i - 1):
        print(symbol, end="")
    print()