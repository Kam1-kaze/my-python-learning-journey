def greet(name):
    print(f"Hello, {name}!")

greet("kamikaze")


def square(num):
    num **= 2
    return num

print(square(2))


def add_numbers(a, b):
    #sums = a + b
    #return sums
    return a + b

print(add_numbers(2,3))



def power(base, exponent=2):
    return base ** exponent

print(power(3, 3))
print(power(4, 10))
print(power(10))
print(power(2, 5))
print(power(2))


def is_even(n):
    if n % 2 == 0:
        return True

    return False

print(is_even(10))
print(is_even(11))
print(is_even(4))
print(is_even(7))


def factorial(n):
    factorials = 1
    for x in range(1, n+1):
        factorials *= x
    return factorials

print(factorial(5))
print(factorial(0))


def is_palindrome(word):
    word = word.lower()
    if word == word[::-1]:
        return "is palindrome"

    return "not palindrome"

print(is_palindrome("word"))
print(is_palindrome("Racecar"))
print(is_palindrome("kamikaze"))
print(is_palindrome("Level"))


def reverse_string(s):
    return s[::-1]

print(reverse_string("kamikaze"))



def is_prime(n):
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    for i in range(3, int(n ** 0.5) +1, 2):
        if n % i == 0:
            return False
    return True

print(is_prime(2))
print(is_prime(1))
print(is_prime(3))
print(is_prime(11))
print(is_prime(16))



def find_max(numbers):
    if not numbers:
        return None
    max_val = numbers[0]
    for num in numbers:
        if num > max_val:
            max_val = num
    return max_val

print(find_max([1,2,3,46,5,667.4,56,4,6,4]))




def fibonacci(n):
    fibonacci_sequence = [0,1]
    for _ in range(1, n):
        fibonacci_sequence.append(fibonacci_sequence[-1] + fibonacci_sequence[-2])
    return fibonacci_sequence[:n]

print(fibonacci(10))



from functools import reduce

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
even_numbers = list(filter(lambda x:x % 2 == 0, numbers))
squared_even_numbers = list(map(lambda x:x * x, even_numbers))
sum_of_squared_even_numbers = reduce(lambda x, y: x + y, squared_even_numbers)

print("Original numbers:", numbers)
print("even numbers:", even_numbers)
print("squared even numbers:", squared_even_numbers)
print("sum of squared even numbers:", sum_of_squared_even_numbers)



def anime_ranking(*args, **kwargs):
    print()
    for arg in args:
        print(arg, end=" ")
    print()
    print()
    for key, value in sorted(kwargs.items(), key=lambda x: x[1], reverse=True):
        print(f"{key:15}: {value}")

anime_ranking("MY", "TOP", "WORKS", "OF", "FICTIONS", "(NOT", "IN", "ORDER)",
              SS= 10,
              LOTR_HOBBITS = 10,
              MT= 9.7,
              RE_ZERO= 9.7,
              TOG = 9.7,
              BATMAN= 9.2,
              MARRIAGE_STORY= 9.5,
              MATRIX = 9.5,
              GED = 8.7,
              ORV = 9.6,
              ONE_PIECE = 9.7)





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
