# Define a global variable for the pirate's name
pirate = "Luffy"

def change_pirate():
    # Declare that we want to use the global variable 'pirate'
    global pirate
    # Print the current value of the global variable
    print("Inside function, initial pirate:", pirate)
    # Modify the global variable
    pirate = "Blackbeard"
    # Print the updated value
    print("Inside function, modified pirate:", pirate)

# Print the global variable before calling the function
print("Global pirate before function call:", pirate)

# Call the function that modifies the global variable
change_pirate()

# Print the global variable after calling the function
print("Global pirate after function call:", pirate)





def make_counter():
    count = 0  # This variable is in the enclosing scope
    def counter():
        nonlocal count  # Allow modification of count from the enclosing scope
        count += 1
        return count
    return counter

# Example usage:
counter_func = make_counter()
print("Counter:", counter_func())  # Output: 1
print("Counter:", counter_func())  # Output: 2
print("Counter:", counter_func())  # Output: 3





x = "global x"  # Global scope

def outer():
    x = "enclosing x"  # Enclosing (nonlocal) scope
    def inner():
        # No local assignment here, so Python will search the enclosing scope
        print("Inside inner:", x)  # Expected: "enclosing x"
    inner()
    print("Inside outer:", x)      # Expected: "enclosing x"

outer()
print("In global scope:", x)         # Expected: "global x"







class Hero:
    species = "Human"  # Class variable

    def __init__(self, name, power):
        self.name = name      # Instance variable
        self.power = power    # Instance variable

    def display_and_increase_power(self):
        print(f"Name: {self.name}, Power: {self.power}, Species: {Hero.species}")
        self.power += 10  # Modify instance variable
        print(f"After power increase, {self.name}'s power is now {self.power}.")

# Example usage:
hero = Hero("Batman", 100)
hero.display_and_increase_power()








def outer():
    x = 0  # Enclosing variable
    print("Before inner:", x)
    def inner():
        nonlocal x  # Allow modification of x from the outer function
        x += 5
        print("Inside inner:", x)
    inner()
    print("After inner:", x)

outer()




global_list = [1, 2, 3]

def modify_list():
    # Append an element to the global list.
    # No global declaration is needed because we're modifying the object, not reassigning the variable.
    global_list.append(4)

modify_list()
print("Global list after modification:", global_list)






def recursive_sum(n):
    total = 0  # Enclosing variable
    def helper(i):
        nonlocal total  # Modify the enclosing variable
        if i > n:
            return
        total += i
        helper(i + 1)
    helper(1)
    return total

print("Sum of numbers from 1 to 5:", recursive_sum(5))  # Expected output: 15






x = 0  # Global variable

def increment():
    global x
    x += 1
    print("After increment, x =", x)

def double():
    global x
    x *= 2
    print("After doubling, x =", x)

print("Initial x =", x)   # 0
increment()               # x becomes 1
double()                  # x becomes 2
increment()               # x becomes 3
double()                  # x becomes 6
print("Final x =", x)     # 6






def outer():
    x = 10
    def inner():
        return x  # inner() can access x from outer()
    return inner

closure_function = outer()
print(closure_function())  # prints 10 # print(outer()())
