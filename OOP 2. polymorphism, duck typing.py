class Swordsman:
    def __init__(self,name: str) -> None:
        self.name = name
    def attack(self) -> None:
        print(f"{self.name}: Three-Sword Style Secret Technique: 3000 Worlds")

class Gunner:
    def __init__(self,name: str) -> None:
        self.name = name
    def attack(self) -> None:
        print(f"{self.name}: Dragon Shot")

class Mage:
    def __init__(self,name: str) -> None:
        self.name = name
    def attack(self) -> None:
        print(f"{self.name}: I Am Atomic")

def battle(moves: list):
    for move in moves:
        print()
        move.attack()

character1 = Swordsman("Roronoa Zoro")
character2 = Gunner("Benn Beckman")
character3 = Mage("Shadow")

characters = [character1, character2, character3]
battle(characters)






class Treasure:
    def __init__(self,coins: int) -> None:
        self.coins = coins

    def __add__(self, other) -> str:
        return f"{self.coins + other.coins} coins"

treasure1 = Treasure(100)
treasure2 = Treasure(225)

print(treasure1 + treasure2)





from abc import ABC, abstractmethod

class SpellCaster(ABC):
    def __init__(self,name: str) -> None:
        self.name = name

    @abstractmethod
    def cast(self):
       pass

class Wizard(SpellCaster):
    def cast(self) -> None:
        print(f"{self.name} casts rock cannon")

class Cleric(SpellCaster):
    def cast(self) -> None:
        print(f"{self.name} casts heal")

def role(spells):
    for spell in spells:
        spell.cast()


if __name__ == '__main__':
    roles = [Wizard("Rudeus"), Cleric("Cliff")]
    role(roles)




class Dragon:
    def __init__(self, name: str)-> None:
        self.name = name

    def fly(self)-> None:
        print(f"{self.name} spreads its wings and soars through the sky!")


class Airship:
    def __init__(self, model: str)-> None:
        self.model = model

    def fly(self)-> None:
        print(f"The airship {self.model} powers up its engines and takes off!")

def fly_away(creature):
    creature.fly()

if __name__ == '__main__':
    dragon = Dragon("Acnologia")
    planes = Airship("Boeing 757")

    fly_away(dragon)
    fly_away(planes)






from abc import ABC, abstractmethod
from math import pi


class Shape(ABC):

    @abstractmethod
    def area(self) -> None:
        pass

class Circle(Shape):
    def __init__(self, name: str, r: float) -> None:
        self.name = name
        self.r = r

    def area(self) -> float:
        return (self.r **2) * pi

class Square(Shape):
    def __init__(self, name: str, w: float) -> None:
        self.name = name
        self.w = w

    def area(self) -> float:
        return self.w **2


class Triangle(Shape):
    def __init__(self, name: str, b: float, h: float) -> None:
        self.name = name
        self.b = b
        self.h = h

    def area(self) -> float:
        return self.b * self.h * 0.5

class Pizza(Circle):
    def __init__(self, name: str, r: float, toppings: str) -> None:
        super().__init__(name, r)
        self.name = name
        self.toppings = toppings

    def area(self) -> float:
        return (self.r **2) * pi

def areas(shapes):
    for shape in shapes:
        # 1) Compute a dimension description based on the actual class
        if isinstance(shape, Circle):
            dims = f"radius: {shape.r}"
        elif isinstance(shape, Square):
            dims = f"width: {shape.w}"
        elif isinstance(shape, Triangle):
            dims = f"base: {shape.b}, height: {shape.h}"
        else:
            dims = "unknown dimensions"

        # 2) Print the result in two lines
        print(f"""\
The {shape.name}'s area is {shape.area():.2f} cm²
With these dimensions: {dims}
""")




if __name__ == "__main__":
    circle = Circle("Circle", 7)
    triangle = Triangle("Triangle", 2, 4)
    square = Square("Square", 4)
    pizza = Pizza("Pizza", 15, "pepperoni")

    shapes = (circle, square, triangle, pizza)
    areas(shapes)
