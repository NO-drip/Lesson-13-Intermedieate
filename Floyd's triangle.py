print("==== STAR PYRAMID ====")
rows = int(input("Please enter the number of rows you want."))
for i in range(rows):
    for j in range(i + 1):
        print("* ", end="")
    print()


print("==== FLOYD'S TRIANGLE ====")
Floyd = int(input("Enter the amount of rows you want."))
number = 1
for i in range (Floyd):
    for j in range (i + 1):
        print(number, end = "")
        number = number + 1
    print()


print("==== DIAMOND NUMBER ART ====")
row_size = int(input("How many rows do you want on the diamond? "))

if row_size % 2 == 0:
    rows_halfed = row_size // 2
else:
    rows_halfed = row_size // 2 + 1

number = 1
space = rows_halfed - 1
for i in range(1, rows_halfed + 1):
        for j in range (1, space + 1):
            print(" ", end="")

    
        space -= 1

        for j in range(2 * i - 1):
            print(number, end="")
            number += 1

        print()


space = 1
for i in range(1, rows_halfed):
    for j in range(1, space + 1):
        print(" ", end="")
    space += 1

    for j in range(2 * (rows_halfed - i) - 1):
        print(number, end="")
        number += 1

    print()

print("==== FINAL SUMMARY ====")
print("\n ==== LOOP ART DESIGN IS COMPLETE! ====")
print("\n In this project we have learned about using nested loops for Triangles and Diamonds.")
print("==== THANKS ====")

