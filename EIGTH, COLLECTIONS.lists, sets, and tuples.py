#num = input("Enter positive integers: ")

#clean_num = list(map(int, num.split()))
#clean_num.sort()
#clean_num.reverse()

#numbers = list(set(clean_num))

#print(numbers)
#print(len(numbers))

#total = 0

#for num in numbers:
#     total += num
#     average = total/len(numbers)

#print(total)
#print(f"{average:0.3f}")




list1 = []
list2 = []

while True:
    user_input1 = input("Enter number for list1 (or type 'done' to finish): ")
    if user_input1.lower() == "done":
        break
    try:
        num1 = int(user_input1)
    except ValueError:
        print("Invalid input for list1. Exiting loop.")
        break
    list1.append(num1)

while True:
    user_input2 = input("Enter number for list2 (or type 'done' to finish): ")
    if user_input2.lower() == "done":
        break
    try:
        num2 = int(user_input2)
    except ValueError:
        print("Invalid input for list2. Exiting loop.")
        break

    list2.append(num2)

print("List1:", list1)
print("List2:", list2)

set1 = set(list1)
set2 = set(list2)

print("set1", set1)
print("set2", set2)
print()

union = set1|set2
print("union is", union)

intersection = set1 & set2
print("intersection is", intersection)

difference1 = set1 - set2
difference2 = set2 - set1
print("difference1 is", difference1)
print("difference2 is", difference2)

symmetric_difference = set1^set2
print("symmetric difference", symmetric_difference)

subset1 = set1.issubset(set2)
subset2 = set2.issubset(set1)
print(subset1)
print(subset2)




num = input("Enter integer: ").split()
numbers = tuple(map(int, num))

print(numbers)

numbers_list = list(numbers)
numbers_list.append(0)
numbers2 = tuple(numbers_list)

print(numbers2.count(0))
print(numbers2)




list1 = [(1,2),(1,2),(2,3),(3,4),(3,4),(4,5),(5,6),(6,7),(7,8),(8,9)]
print(list1)

list11 = list(set(list1))
print(list11)

for a,b in list11:
        total = a + b
        print(f"Tuple ({a}, {b}) sum: {total}")

sums = [sum(pair) for pair in list11]
sums_tuple = tuple(sums)
print(sums_tuple)






foods = []
prices = []
total = 0

while True:
    food = input("What would you like: ")
    if food == "q":
        break
    else:
        price = float(input(f"What is price of {food}: "))
        foods.append(food)
        prices.append(price)
print()
print("_"*6, "YOUR CART", "_"*6)

for food in foods:
    print(food, end=" ")

for price in prices:
        total += price

print()
print(f"your total is: {total}")




num_pad = [(1,2,3),
           (4,5,6),
           (7,8,9),
           ("*",0,"#")]

for row in num_pad:
    for num in row:
        print(num, end=" ")
    print()






questions = ("1. Which of the following is not a vector quantity: ",
             "2. Which of the following is not a consequence of a force: ",
             "3. The motion of the prongs of a sounding tuning fork is: ",
             "4. Which of the following is a derived unit: ",
             "5. Which of the following is not a property of longitudinal waves: ")
options = (("A. Momentum", "B. Force", "C. Velocity", "D. Temperature", "E. Displacement"),
           ("A. Weight", "B. Surface tension", "C. Gravitation pull", "D. Magnetic-force", "E. Electric force"),
           ("A. Random", "B. Translational", "C. Rotational", "D. Vibratory", "E. Vibratory and Rotational"),
           ("A . Meter", "B. Coulomb", "C. Kilogram", "D. Second", "E. Ampere"),
           ("A. Compression", "B. Reflection", "C. Refraction", "D. Polarization", "E. Diffraction"))

answers = ("D", "B", "D", "B", "D")
attempts = []
questions_num = 0
score = 0

for question in questions:
    print()
    print("_"*60)
    print(question)
    for option in options[questions_num]:
        print(option)
    attempt = input("Enter answer: ").upper()
    if attempt == answers[questions_num]:
        score += 1
        print("Correct")
    else:
        print('Incorrect')
    attempts.append(attempt)
    questions_num += 1

print()
print("_"*30)
print(" "*10, "RESULTS", " "*10)
print("_"*30)
print()
print(f"THE CORRECT ANSWERS WERE:")
for answer  in answers:
    print(answer, end=" ")

print(f"\nYOUR ANSWERS WERE:")
for attempt in attempts:
    print(attempt, end=" ")
print()

score = int((score/len(questions)) * 100)
print(f"YOUR FINIAL SCORE IS: {score}%")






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