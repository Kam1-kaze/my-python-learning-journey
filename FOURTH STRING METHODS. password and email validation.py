# string methods

# Word Count

# sentence = input("")

# print(len(sentence.split(" ")))

# alpha = all(char.isalpha() for char in sentence)

# if alpha:
#    print("is all letters")
# else:
#    print("not all letters")


# Sentence Validation

sentence = input("Enter a sentence: ").strip()

if sentence and sentence[0].isupper() and sentence.endswith(('.', '!', '?')):
    print("Valid Sentence")
else:
    print("Invalid Sentence")



# Get a string input from the user
user_string = input("Enter a string: ")

# Count the number of uppercase letters in the string
uppercase_count = sum(1 for char in user_string if char.isupper())

# Count the number of digits in the string
digit_count = sum(1 for char in user_string if char.isdigit())

# Print the results
print("Number of uppercase letters:", uppercase_count)
print("Number of digits:", digit_count)





# string methods

# Name= input("Who are you?:")
# name = Name.upper()
# print(f"Hello {name}!")

# if len(name) > 12:
#     print(f"your name {name} is quite long")
# elif name.endswith("."):
#    print("Is this your full name")
# elif not name.find(" ") == -1:
#    print("Come on bro what kind of name have a space")
# elif not name.isalpha():
#    print("with numbers too, really bro")
# else:
#    print(f"welcome {name} bro")



# string methods

# Step 1: Get input from the user
# user_input = input("Enter a string: ")

# Step 2: Preprocess the string (remove spaces, punctuation, and make it lowercase)
# cleaned_input = ''.join(char.lower() for char in user_input if char.isalnum())

# Step 3: Check if the cleaned string is a palindrome
# is_palindrome = cleaned_input == cleaned_input[::-1]

# Step 4: Print the result
# if is_palindrome:
#    print("Palindrome!")
# else:
#   print("Not a palindrome!")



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




import string

title = "Shadow Slave"

clean = str.maketrans(string.ascii_uppercase, string.ascii_lowercase)
lower_title = title.translate(clean)

print(lower_title)