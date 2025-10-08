
import random

straw_hats = ["Luffy", "Zoro", "Sanji", "Nami", "Usopp", "Chopper", "Robin", "Franky", "Brook", "Jimbe"]
straw_hats = [_.lower() for _ in straw_hats]

hangman_art = {0: ('   ',
                   '   ',
                   '   '),
               1: (' o ',
                   '   ',
                   '   '),
               2: (' o ',
                   ' | ',
                   '   '),
               3: (' o ',
                   '/| ',
                   '   '),
               4: (' o ',
                   '/|\\',
                   '   '),
               5: (' o ',
                   '/|\\',
                   '/  '),
               6: (' o ',
                   '/|\\',
                   '/ \\')}

def divider():
    print("*" * 20)

def display_art(wrong):
    divider()
    for line in hangman_art[wrong]:
        print(line)
    divider()

def display_hint(hint):
    print(" ".join(hint).upper())

def display_answer(answer):
    print(" ".join(answer).upper())

def main():
    answer = random.choice(straw_hats)
    hint = ['_'] * len(answer)
    wrong = 0
    guessed = set()
    running = True

    while running:
        display_art(wrong)
        display_hint(hint)
        guess = input("Enter a letter: ").strip().lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Invalid input❌❌")
            print("Enter valid guess")
            continue

        if guess in guessed:
            print("Letter already guessed")
            continue
        guessed.add(guess)

        if guess in answer:
            for i in range(len(answer)):
                if answer[i] == guess:
                    hint[i] = guess
        else:
            wrong += 1

        if '_' not in hint:
            display_art(wrong)
            display_answer(answer)
            print("YOU WIN!🎉🎊🎆")
            running = False
        elif wrong == len(hangman_art) - 1:
            display_art(wrong)
            display_answer(answer)
            print("YOU LOSE!😥😔")
            print("Better Luck Next Time")
            running = False



if __name__ == '__main__':
    main()















#HANG MAN VERSION TWO
import random

straw_hats = ["Luffy", "Zoro", "Sanji", "Nami", "Usopp", "Chopper", "Robin", "Franky", "Brook", "Jimbe"]
straw_hats = [_.lower() for _ in straw_hats]

hangman_art = {0: ('   ',
                   '   ',
                   '   '),
               1: (' o ',
                   '   ',
                   '   '),
               2: (' o ',
                   ' | ',
                   '   '),
               3: (' o ',
                   '/| ',
                   '   '),
               4: (' o ',
                   '/|\\',
                   '   '),
               5: (' o ',
                   '/|\\',
                   '/  '),
               6: (' o ',
                   '/|\\',
                   '/ \\'),
               7: ('|o ',
                   '/|\\',
                   '/ \\'),
               8: ('|_o ',
                   ' /|\\',
                   ' / \\')}

def divider():
    print("*" * 20)

def display_art(wrong, level):
    divider()
    stages = [hangman_art[i] for i in sorted(hangman_art)]
    if level == "easy":
        idx = wrong
    elif level == "medium":
        # skip every other stage so you get 6 total steps out of 8
        medium_keys = [0,1,2,3,4,6,8]
        idx = medium_keys[wrong]
    else:  # hard
        # only 4 steps: [0,4,8]
        hard_keys = [0,1,4,6,8]
        idx = hard_keys[wrong]
    for line in stages[idx]:
        print(line)
    divider()


def display_hint(hint):
    print(" ".join(hint).upper())

def display_answer(answer):
    print(" ".join(answer).upper())

def choose_difficulty():
    while True:
        level = input("Choose difficulty (easy/medium/hard): ").strip().lower()
        if level == "easy":
            return level, 8
        elif level == "medium":
            return level, 6
        elif level == "hard":
            return level, 4
        else:
            print("Invalid choice. Try again.")


def play_again():
    return input("Play again? (y/n): ").strip().lower() == 'y'


def main():
    answer = random.choice(straw_hats)
    hint = ['_'] * len(answer)
    wrong = 0
    guessed = set()
    running = True
    level, max_wrong = choose_difficulty()

    while running:
        display_art(wrong,level)
        print(f"Lives left: {max_wrong - wrong}")
        display_hint(hint)
        print(f"Guessed so far: {' '.join(sorted(guessed)).upper()}")
        guess = input("Enter a letter: ").strip().lower()

        if len(guess) != 1 or not guess.isalpha():
            print("Invalid input❌❌")
            print("Enter valid guess")
            continue

        if guess in guessed:
            print("Letter already guessed")
            continue
        guessed.add(guess)

        if guess in answer:
            for i in range(len(answer)):
                if answer[i] == guess:
                    hint[i] = guess
        else:
            if level == "easy":
                wrong += 1  # Maybe increase this if easy is too easy
            elif level == "hard":
                wrong += 1
            elif level == "medium":
                wrong += 1

        if '_' not in hint:
            display_art(wrong,level)
            print(f"Lives left: {max_wrong - wrong}")
            display_answer(answer)
            print("YOU WIN!🎉🎊🎆")
            running = False
        elif wrong == max_wrong:
            display_art(wrong,level)
            print(f"Lives left: {max_wrong - wrong}")
            display_answer(answer)
            print("YOU LOSE!😥😔")
            print("Better Luck Next Time")
            running = False


def game():
    divider()
    print("WELCOME TO STRAW HAT HANGMAN 🏴‍☠️")
    print("Guess the name of a Straw Hat Pirate!")
    divider()
    while True:
        main()
        if not play_again():
            break


if __name__ == '__main__':
    game()
