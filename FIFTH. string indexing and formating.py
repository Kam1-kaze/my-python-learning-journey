# Question On  string indexing

Nickname = input("").strip()

print("Nickname[0]",Nickname[0])
print("Nickname[-1]",Nickname[-1])
print("Nickname[::-1]",Nickname[::-1])
print("Nickname[::2]",Nickname[::2])
print("Nickname[3:]",Nickname[3:])
print("Nickname[0:]",Nickname[0:])
print("Nickname[:8]",Nickname[:8])
print("Nickname[3:7]",Nickname[3:7])
print("Nickname[:4]",Nickname[:4])
print("Nickname[:5]",Nickname[:5])
print("Nickname[:10]",Nickname[:10])

#if len(Nickname) % 2 == 0:
#    middle = len(Nickname) // 2
#    middle_1 = len(Nickname) // 2 - 1
#    print(Nickname[middle_1:middle + 1])
#else:
#    middle = len(Nickname) // 2
#    print(Nickname[middle])





# questions on format specifiers

#import math

#D = float(input("Enter the Diameter: "))
#Name = "Kamikaze"
#Age = 22

#Area = (math.pi * pow(D, 2)) / 4
#Volume = (math.pi * pow(D, 3)) / 6

#print(f"Hello {Name:!<15}!")
#print(f"You are {Age:<3}old!")
#print(f"The Area is {Area:.3f}")
#print(f"The Volume is {Volume:.3f}")




# Print the table header with each column 6 characters wide
#print(f"{'Num':6} {'Square':6} {'Cube':6}")

# Loop from 1 to 10 and print each number with its square and cube in aligned columns
#for i in range(1, 11):
#    print(f"{i:6d} {i**2:6d} {i**3:6d}")
