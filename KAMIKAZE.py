# string methods

# Password Validation

# import string

# Password = input("input your password: ")

# Upper = any(char.isupper() for char in Password)
# Digits = any(char.isdigit() for char in Password)
# Lower = any(char.islower() for char in Password)
# Special = any(char in string.punctuation for char in Password)
# Count = len(Password) >= 8

# if Upper and Digits and Lower and Special and Count:
#    print("valid password")
# else:
#    print("invalid password")


# string methods

# Email Validation

# email = input("input email address: ")

# if (email.count("@") == 1 and email.find("@") > 0 and
#        "." in email[email.find("@") + 1:] and
#       len(email.split(".")[-1]) > 1):
#   print("valid email")
# else:
#    print("invalid email")


# import re

# email = input("input email address: ")

# email_pattern = r"^[a-zA-Z0-9.-=/_%]+@[a-zA-Z.-]+\.[a-zA-Z.]{2,}$"

# if re.match(email_pattern,email):
#    print("valid email")
# else:
#    print("invalid email")


import time

timer = int(input("Enter time in seconds: "))

for x in range(timer, 0, -1):
    seconds = int(x % 60)
    minutes = int(x/60) % 60
    hours = int(x/3600)
    print(f"{hours:02}:{minutes:02}:{seconds:02}")
    time.sleep(1)

print("TIMES UP!")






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



