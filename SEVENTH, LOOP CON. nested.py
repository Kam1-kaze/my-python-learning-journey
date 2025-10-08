#M = int(input("Enter the number of multiplication tables to generate: "))

#for i in range(1, M + 1):
 #   print(f"\nMultiplication Table for {i}:")
#    for j in range(1, 11):
 #       product = i * j
 #       print(f"{i:2d} x {j:2d} = {product:3d}")

 #   print("-" * 20)




#ROW = int(input("Enter number of rows: "))
#COLUMNS = int(input("Enter number of columns: "))
#SYMBOL = input("Enter symbol: ")

#for x in range(ROW):
#    for y in range(COLUMNS):
#        print(SYMBOL, end=" ")

#    print()




#M = int(input("Enter the number of multiplication tables to generate: "))

#for i in range(1, M + 1):
#    print(f"\nMultiplication Table for {i}:")
 #   print("-" * 20)
 #   for j in range(1, 6):
  #      product = i * j
   #     print(end="" f"{i:2d} x {j:2d} = {product:3d}")

 #   print()




#num = int(input("Enter number: "))

#for x in range(1, num+1):
#    for y in range(1, num+1):
#        print(end=" " f"({x},{y})")

 #   print()




#row = int(input("Enter number of rows: "))

#for x in range(1, row + 1):
 #   print(end="" " " * (row - x))
 #   for y in range(x):
 #       print(end="" "* ")

 #   print()



matrix = []
total = 0

for x in range(3):
    row = []
    for y in range(3):
        while True:
            user_input = input(f"Please enter element for row {x + 1}, column {y + 1}: ")
            try:
                element = float(user_input)
            except ValueError:
                print("Invalid element for matrix. Enter a valid element.")
                continue
            if element < 0:
                print(f"Please enter a positive number for element in row {x + 1}, column {y + 1}.")
                continue
            break
        row.append(element)
    matrix.append(row)

print("\nThe 3x3 Matrix is:")
for row in matrix:
    for element in row:
        total += element
        print(f"{element:8.2f}", end=" ")
    print("\n")

print(f"\nTotal Sum of the matrix elements: {total:.2f}")