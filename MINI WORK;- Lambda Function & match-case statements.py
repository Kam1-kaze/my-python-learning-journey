square = lambda x: x * x
num = int(input("Enter your num: "))
print(f"The square of {num} is {square(num)}")


menu = ["banana", "apple", "cherry", "date"]
print(sorted(menu, key=lambda item: len(item)))


menu = ["banana", "apple", "cherry", "date"]
print(sorted(menu, key=lambda item: len(item), reverse=True))


menu = [2, 5, 3, 4]
print(list(map(lambda x: x**2, menu)))

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
print(list(filter(lambda x:x % 2 == 0, numbers)))




def role(character):
    match character.lower():
        case "luffy":
            return "captain"
        case "zoro":
            return "Swordsman"
        case "sanji":
            return "Cook"
        case "nami":
            return "Navigator"
        case _:
            return "Crew Member"

print(role("Zoro"))
print(role("LUFFY"))
print(role("Sanji"))
print(role("Usopp"))



def bounty_value(value):
    match value:
        case _ if value < 1_000_000:
            return "Low"
        case _ if 1_000_000 <= value < 10_000_000:
            return "Medium"
        case _:
            return "High"


print(bounty_value(1000))
print(bounty_value(5_000_000))
print(bounty_value(1_000_000))
print(bounty_value(100_000_000))


def coordinate_info(coord):
    match coord:
        case(0, 0):
            return "At the origin"
        case (x, 0):
            return "On the X-axis"
        case (0, y):
            return "On the Y-axis"
        case (x, y) if x > 0 and y > 0:
            return "Quadrant I"
        case (x, y) if x < 0 < y:
            return "Quadrant II"
        case (x, y) if x < 0 and y < 0:
            return "Quadrant III"
        case (x, y) if x > 0 > y:
            return "Quadrant IV"
        case _:
            return "invalid coordinate"

print(coordinate_info((0, 0)))
print(coordinate_info((0, 10)))
print(coordinate_info((10, 0)))
print(coordinate_info((10, 10)))
print(coordinate_info((-10, 10)))
print(coordinate_info((-10, -10)))
print(coordinate_info((10, -10)))



def bounty_message(info):
    match info:
        case {"bounty": bounty} if bounty > 500_000_000:
            return "High Bounty"
        case {"bounty": bounty} if 100_000_000 < bounty < 500_000_000:
            return "Moderate Bounty"
        case {"bounty": bounty}:
            return "Low Bounty"
        case _:
            return "No bounty information available."


print(bounty_message({"name": "Luffy", "bounty": 3_000_000_000}))
print(bounty_message({"name": "Nami", "bounty": 366_000_000}))
print(bounty_message({"name": " Zoro", "bounty": 1_111_000_000}))
print(bounty_message({"name": " Suleiman", "bounty": 67_000_000}))
print(bounty_message({"name": "Cavendish"}))




def fibonacci(n):
    match n:
        case 0:
            return 0
        case 1:
            return 1
        case _:
            return fibonacci(n-1) + fibonacci(n-2)

# Test examples:
print(f"Fibonacci(0): {fibonacci(0)}")  # 0
print(f"Fibonacci(1): {fibonacci(1)}")  # 1
print(f"Fibonacci(5): {fibonacci(5)}")  # 5
print(f"Fibonacci(10): {fibonacci(10)}") # 55
