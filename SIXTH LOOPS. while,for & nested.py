# while loops questions

#Num = int(input("Enter number: "))
#i = 1
#total = 0
#while i <= Num:
#    print(f"your number is {i}")
#    print(f"your sum is {total}")
#    total += i
#    i += 1

#print(f"your age is {Num}")
#print(f"your total sum is {total}")





#Num = int(input("Enter number: "))
#i = 1
#factorial = 1
#while i <= Num:
#    print(f"your number is {i}")
#    factorial *= i
#    i += 1
#    print(f"your sum is {factorial}")

#print(f"your age is {Num}")
#print(f"your total sum is {factorial}")




num = int(input("Enter a positive integer: "))

original_num = num

reversed_num = 0

while num > 0:
    digit = num % 10
    reversed_num = reversed_num * 10 + digit
    num = num // 10

print("The reversed number of", original_num, "is:", reversed_num)




#Principal = 0
#rate = 0
#time = 0

#while Principal <= 0:
#    Principal = int(input("Enter Principal: "))
#    if Principal <= 0:
#        print("Principal can't less or equal zero")

#while rate <= 0:
#    rate = int(input("Enter rate: "))
#    if rate <= 0:
#        print("rate can't less or equal zero")

#while time <= 0:
#    time = int(input("Enter time: "))
#    if time <= 0:
#        print("time can't less or equal zero")

#print(Principal)
#print(rate)
#print(time)

#Annual = Principal * (1 + rate/100) ** time
#print(Annual)




# Question for loops

Num = int(input("Enter number: "))

for x in range(1, Num + 1):
    if x % 2 == 0:
        print("x:",x)
        print(f"{Num} * {x}: {Num * x}")




#sentence = input("Enter a sentence")
#vowel = "AEIOUaeiou"

#vowel_count = 0

#for char in sentence:
#    if char in vowel:
#        vowel_count += 1

#print(f"the vowel count is {vowel_count}")





#sentence = input("Enter a sentence: ")
#vowels = "aeiouAEIOU"

#while True:
 #   if sentence == "":
  #      print("INVALID SENTENCE")
 #       sentence = input("Enter a sentence: ")
 #   else:
 #       print("PROCESSED")
 #       break

#words = sentence.split()
#print(words)
#for index, word in enumerate(words, start=1):
#    reversed_word = word[::-1]
#    vowel_count = sum(1 for char in word if char in vowels)
 #   word_length = len(word)
    # Now, format the data for output (for example, using f-strings)
  #  print(f"{index:2d} {word:10s} {reversed_word:10s} {vowel_count:6d} {word_length:6d}")



Num = int(input("Enter positive integer: "))

Fizz_count = 0
Buzz_count = 0
FizzBuzz_count = 0
x_count = 0

while Num < 0:
    print("Number can't be Negative")
    Num = int(input("Enter positive integer: "))

for x in range(1, Num):
    if x % 3 == 0 and not x % 5 == 0:
        Fizz_count += 1
        print("Fizz")
    elif x % 5 == 0 and not x % 3 == 0:
        Buzz_count += 1
        print("Buzz")
    elif x % 3 == 0 and x % 5 == 0:
        FizzBuzz_count += 1
        print("FizzBuzz")
    else:
        x_count += 1
        print(x)

print(f"{'x':4} {'FIZZ':6} {'BUZZ':6} {'FIZZBUZZ':10}")
print(f"{x_count:}{Fizz_count:6}{Buzz_count:6}{FizzBuzz_count:10}")




