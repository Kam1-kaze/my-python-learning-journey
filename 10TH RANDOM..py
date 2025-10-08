import random

highest_num = 100
lowest_num = 1
guesses = 0
#running = True

print('WELCOME TO MY NUMBER GUESSING GAME!!!!')
print(f"You're to choose a number between {lowest_num} and {highest_num}")

Num = random.randint(lowest_num, highest_num)
while True:
    guess = input("Enter your num: ").strip()
    if guess.isdigit():
        guess = int(guess)
        guesses += 1
        if guess < lowest_num or guess > highest_num:
            print("Guess is out of range")
            print(f"You're to choose a number between {lowest_num} and {highest_num}")
        elif guess < Num:
            print("your num is too low")
        elif guess > Num:
            print("your num is too high")
        else:
            print(f"Your num is correct, the Number was {Num}")
            print(f"You gotten the Number in {guesses} guesses")
            break #running = False
    else:
        print("Invalid num")
        print(f"You're to choose a number between {lowest_num} and {highest_num}")





import random

options = ("Rock", "Paper", "Scissors")
options = tuple(map(str.lower, options))
playing = True

while playing:
    player = None
    computer = random.choice(options)
    while player not in options:
        player = input("please Enter a choice (Rock, Paper, Scissors)").lower()

    print("player: ", player)
    print("computer: ", computer)
    if player == "rock" and computer == "scissors":
        print("You Win!")
    elif player == "paper" and computer == "rock":
        print("You Win!")
    elif player == "scissors" and computer == "paper":
        print("You Win!")
    elif player == computer:
        print("Is A Tie!")
    else:
        print("You Lose!")

    if input("play again (y/n): ").lower() != "y": #if not input("play again (y/n): ").lower() == "y":
        playing = False




#Random Dice Roll Simulator

import random

dice_counter = {}
num = 0

while num < 100:
    roll = random.randint(1, 6)
    print("Your roll is: ",roll)
    if roll in dice_counter:
            dice_counter[roll] += 1
    else:
        dice_counter[roll] = 1
    num += 1

print("\n Dice Roll Simulation (100 rolls)")
print(f" {'Face':^4}   {'Count':^5}")
print("-" * 15)
for  roll, freq in dice_counter.items():
    print(f"{roll:>4}: {freq:>5}")





#Random Integer List Generator

import random
while True:
    num = input("Enter your num: ").strip()
    if num.isdigit():
        num = int(num)
        if num < 0:
            print("number is out of range")
        else:
            break
    else:
        print("Invalid num")

minimum = 1
maximum = 100
list1  = []
count = 0
total = 0

while count < num:
    nums = random.randint(minimum, maximum)
    print("Your number is: ",nums)
    list1.append(nums)
    count += 1
print()
print(list1)
print()
for numbers in list1:
     total += numbers
average = total/len(list1)

print(total)
print(f"{average:0.3f}")
print(max(list1))
print(min(list1))







#Random List Shuffler

import random

num = input("Enter your num: ").split(",")
num = [int(x) for x in num if x.strip().isdigit()]  # Skip invalid inputs
print(num)

random.shuffle(num)
print(num)



#Random Password Generator

import random
import string

def generate_password(length):
    characters = string.ascii_letters + string.digits + string.punctuation

    if length < 8:
        print("Error: Password length should be at least 4 characters for security.")
        return None
    password = ''.join(random.choice(characters) for _ in range(length))
    return password

while True:
    try:
        length = int(input("Enter the desired password length: "))
        if length > 0:
            break
        else:
            print("Error: Please enter a positive integer.")
    except ValueError:
        print("Error: Invalid input. Please enter a positive integer.")

PASSWORD1 = generate_password(length)
if PASSWORD1:
    print(f"Generated Password: {PASSWORD1}")





#Lottery Number Picker
import random

winning_nums = tuple(random.sample(range(1,50), 6))

print(winning_nums)
print(sorted(winning_nums))






#dice roller program ⚂

import random
#print("\u25CF \u250C \u2500 \u2510 \u2502 \u2514 \u2518")
#● ┌ ─ ┐ │ └ ┘

"┌─────────┐"
"│         │"
"│         │"
"│         │"
"└─────────┘"

dice_cube = {1:  ("┌─────────┐",
                  "│         │",
                  "│    ●    │",
                  "│         │",
                  "└─────────┘"),
              2: ("┌─────────┐",
                  "│ ●       │",
                  "│         │",
                  "│       ● │",
                  "└─────────┘"),
              3: ("┌─────────┐",
                  "│ ●       │",
                  "│    ●    │",
                  "│       ● │",
                  "└─────────┘"),
              4: ("┌─────────┐",
                  "│ ●     ● │",
                  "│         │",
                  "│ ●     ● │",
                  "└─────────┘"),
              5: ("┌─────────┐",
                  "│ ●     ● │",
                  "│    ●    │",
                  "│ ●     ● │",
                  "└─────────┘"),
              6: ("┌─────────┐",
                  "│ ●     ● │",
                  "│ ●     ● │",
                  "│ ●     ● │",
                  "└─────────┘")
              }

dice_count = []
total = 0
roll_num = int(input("Enter a number of rolls: "))

for die in range(roll_num):
    dice_count.append(random.randint(1,6))
print(dice_count)

#for die in range(roll_num):
#    for line in dice_cube.get(dice_count[die]):
#        print(line)

for line in range(5):
    for die in dice_count:
        print(dice_cube.get(die)[line], end=" ")
    print()

for die in dice_count:
    total += die
print(f"your total is: {total}")
