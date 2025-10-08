# My first codes
# first to third class

# strings
#first_name = "kamikaze"
#food = "burger"
#email = "skipponafool@fake.com"


# integers
#age = 22
#day = 3
#year = 2003

# floats
#gpa = 3.53
#fix = 17.5

# boolean
#like = True
#new = True
#smoke = False

#print(f"hello {first_name}")
#print(f"your favorite food is {food}")
#print(f"your mail is {email}")
#print(f"next year you would be {age} years old")
#print(f"you were born on the {day} of januray, {year}")
#print(f"you have a gpa of {gpa}")
#print(f"you need about ${fix} to fix you pc")
#if like:
#    print("you like el")
#else :
#    print("you don't like anyone")
#if new:
#    print("you also need a new pc")
#else :
#    print("you don't need a new pc")
#if smoke:
 #   print("you do smoke")
#else :
#    print("you don't smoke")

#print(type(first_name))
#print(type(age))
#print(type(gpa))
#print(type(smoke))



# My second codes
# Creating a preliminary gpa calculator
# Fourth to fifth class


#Name = input("what's is your name?: ")
#first_year_total = float(input("what was your 1st year total unit?: "))
#first_year_course_units = float(input("what was the units of that year?: "))

#second_year_total = float(input("what was your 2nd year total unit?: "))
#second_year_course_units = float(input("what was the units of that year?: "))

#third_year_total = float(input("what was your 3rd year total unit?: "))
#third_year_course_units = float(input("what was the units of that year?: "))

#fourth_year_total = float(input("what was your 4th year total unit?: "))
#fourth_year_course_units = float(input("what was the units of that year?: "))

#total_accumulated_units = first_year_total + second_year_total + third_year_total + fourth_year_total
#total_course_units = first_year_course_units + second_year_course_units + third_year_course_units + fourth_year_course_units

#GPA = total_accumulated_units/total_course_units

#print(f"your total_accumulated_units is {total_accumulated_units}")
#print(f"your total_course_units is {total_course_units}")
#print(f"therefore your total GPA for 4 years is {round(GPA, 2)}")
#print(type(GPA))



#import string

# Prompt the user for a non-empty paragraph.
#while True:
#    paragraph = input("Enter a paragraph: ").strip()
 #   if paragraph:
  #      break
 #   else:
#        print("Error: Please enter a non-empty paragraph.")

# Remove punctuation and convert to lowercase.
#translator = str.maketrans('', '', string.punctuation)
#cleaned_paragraph = paragraph.translate(translator).lower()

# Split the paragraph into words.
#words = cleaned_paragraph.split()

# Count the frequency of each word using a dictionary.
#word_freq = {}
#for word in words:
 #   word_freq[word] = word_freq.get(word, 0) + 1

# Print a formatted table of word frequencies.
#print("\nWord Frequency Table:")
#print("{:15s}{}".format("Word", "Frequency"))
#print("-" * 25)
# Sorting the words alphabetically for easier reading.
#for word, freq in sorted(word_freq.items()):
#    print("{:15s}{:d}".format(word, freq))
