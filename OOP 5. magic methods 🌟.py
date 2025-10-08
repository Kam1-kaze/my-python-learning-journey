class Wizard:
    """A magic user with a name and power level."""
    def __init__(self, name: str, level: int) -> None:
        if level < 1:
            raise ValueError("Level must be at least 1")
        self.name = name
        self.level = level

    def __str__(self) -> str:
        return f"{self.name} (Level {self.level})"

    __repr__ = __str__

# Demo
if __name__ == "__main__":
    wiz = Wizard("Gandalf the Grey", 99)
    print(wiz)           # Gandalf the Grey (Level 99)
    print([wiz])         # [Gandalf the Grey (Level 99)]






class Attacker:
    def __init__(self, name: str, power: int) -> None:
        self.name = name
        self.power = power

    def __mul__(self, multiplier) -> int:
        """
        Called for attacker * multiplier.
        Returns total damage as an integer.
        """
        if not isinstance(multiplier, (int, float)):
            return NotImplemented
        damage = self.power * multiplier
        print(f"{self.name} attacks with power {self.power} × {multiplier} = {damage}")
        return damage

    def __rmul__(self, multiplier) -> int:
        """
        Called for multiplier * attacker.
        Delegates to __mul__ so both orders work.
        """
        return self.__mul__(multiplier)


# Demonstration
if __name__ == "__main__":
    zoro = Attacker("Roronoa Zoro", 50)
    sanji = Attacker("Vinsmoke Sanji", 40)

    # Attacker * number
    dmg1 = zoro * 3
    print("Damage dealt:", dmg1)      # 150

    # Number * Attacker
    dmg2 = 4 * sanji
    print("Damage dealt:", dmg2)      # 160

    # Mixed order in a battle sequence
    total = zoro * 2 + 5 * sanji
    print("Total damage:", total)     # 50*2 + 40*5 = 100 + 200 = 300





from math import gcd

class Fraction:
    def __init__(self, num: int, den: int)-> None:
        if den == 0:
            raise ValueError
        g = gcd(num, den)
        self.num = num//g
        self.den = den//g

    def __add__(self, other):
        if not isinstance(other, Fraction):
            return NotImplemented
        return Fraction(self.num * other.den + other.num * self.den, self.den * other.den)

    def __mul__(self, other):
        if not isinstance(other, Fraction):
            return NotImplemented
        return Fraction(self.num * other.num, self.den * other.den)

    def __eq__(self, other):
        if not isinstance(other, Fraction):
            return NotImplemented
        elif self.num == other.num and self.den == other.den:
            return "Equal"
        return "Not Equal"

    def __str__(self) -> str:
        return f"{self.num}/{self.den}"


if __name__ == "__main__":
    f1 = Fraction(1, 2)
    f2 = Fraction(3, 4)
    f3 = Fraction(2, 4)
    print("Add:", f1 + f2)
    print("Multiply:", f1 * f2)
    print(f1 == f3)






class Fellowship:
    def __init__(self, members: list) -> None:
        """
        Initialize the Fellowship with a list of member names.
        """
        self.members = members

    def __len__(self) -> int:
        """
        Called by len(fellowship). Returns number of members.
        """
        return len(self.members)

    def add_member(self, name: str) -> None:
        """
        Optional helper to add a new member.
        """
        self.members.append(name)

    def __str__(self) -> str:
        """
        Friendly string listing the fellowship.
        """
        return "Fellowship members: " + ", ".join(self.members)


# Demonstration
if __name__ == "__main__":
    # Start with the original nine from The Lord of the Rings
    members = [
        "Aragorn", "Legolas", "Gimli", "Frodo",
        "Samwise", "Gandalf", "Boromir", "Merry", "Pippin"
    ]
    fellowship = Fellowship(members)

    print(fellowship)               # Fellowship members: Aragorn, Legolas, ...
    print("Size:", len(fellowship)) # Size: 9

    # Add a bonus member (e.g., Shadow Slave cameo!)
    fellowship.add_member("Nephis")
    print(fellowship)               # Fellowship members: Aragorn, ..., Nephis
    print("New size:", len(fellowship))  # New size: 10






class Party:
    def __init__(self, members: list) -> None:
        self.members = members

    def __getitem__(self, index):
        return self.members[index]

    def __str__(self) -> str:
        return "Party members: " + ", ".join(self.members)

if __name__ == '__main__':
    party = Party(["Rudeus", "Sylphy", "Eris", "Ruijerd"])
    print(party[0])  # Rudeus
    print(party[2])  # Eris
    print(party)






class Shadows:
    name = "sunny"
    def __init__(self, shadow: str) ->None:
        self.shadow = shadow

    def __call__(self):
        print(f"{Shadows.name} called upon his Shadow {self.shadow}")

if __name__ == '__main__':
    shadows = Shadows('Saint')
    shadows()






class Kingdom:
    def __init__(self, citizens: list)-> None:
        self.citizens = citizens

    def __contains__(self, name: str) -> bool:
        return name in self.citizens

if __name__ == '__main__':
    elbaf = Kingdom(["Dorry", "Brogy", "Loki"])
    print("Brogy" in elbaf)  # True
    print("Usopp" in elbaf)  # False







class MagicItem:
    def __init__(self, name: str, power_level: int) -> None:
        self.name = name
        self.power_level = power_level

    def __bool__(self) -> bool:
        return self.power_level > 0

if __name__ == '__main__':
    staff = MagicItem("Staff of El-Rune", 0)
    orb = MagicItem("Orb of Truth", 45)

    if staff:
        print("This staff has power!")
    else:
        print("This staff is powerless.")
    if orb:
        print("Orb glows brightly!")

    print(bool(staff)) # False, because staff.power_level == 0
    print(bool(orb))  # True, because orb.power_level == 45






class SpellBook:
    def __init__(self):
        self.spells = {
            "Fireball": lambda target: print(f"🔥 You hurl a Fireball at {target}!"),
            "Heal": lambda target: print(f"✨ You cast Heal on {target}."),
            "Ice": lambda target: print(f"❄️  You freeze {target} with an Ice spell!")
        }

    def __call__(self, name: str, target: str = "the enemy"):
        spell = self.spells.get(name.capitalize())
        if spell:
            spell(target)
        else:
            print(f"Spell '{name}' not found in your SpellBook.")

if __name__ == '__main__':
    book = SpellBook()
    book("fireball")
    book("Fireball", "Orc")  # 🔥 You hurl a Fireball at Orc!
    book("Heal", "Fellow")  # ✨ You cast Heal on Fellow.
    book("Lightning")




class Elf:
    __slots__ = ("name", "age")
    def __init__(self, name: str, age: int):
        self.name = name
        self.age = age

if __name__ == '__main__':
    elf = Elf("Slyphiette", 16)
    print(elf.name, elf.age)

    try:
        elf.weapon = "Wand"
    except AttributeError as e:
        print("Error:", e)





class Elf:
    __slots__ = ("name", "age", "__dict__")
    def __init__(self, name: str, age: int):
        self.name = name
        self.age = age

if __name__ == '__main__':
    elf = Elf("Slyphiette", 16)
    print(elf.name, elf.age)

    elf.weapon = "Wand"
    elf.husband = "Rudy"
    print(elf.weapon)
    print(elf.husband)
    print(elf.__dict__)







class Book:

    def __init__(self, title: str, author: str, num_pages: int):
        self.title = title
        self.author = author
        self.num_pages = num_pages

    def __str__(self):
        return f"{self.title} by {self.author}"

    def __eq__(self, other):
        return self.title == other.title and self.author == other.author

    def __lt__(self, other):
        return self.num_pages < other.num_pages

    def __gt__(self, other):
        return self.num_pages > other.num_pages

    def __add__(self, other):
        return f"{self.num_pages + other.num_pages} pages"

    def __contains__(self, keyword):
        return keyword in self.title or keyword in self.author

    def __getitem__(self, key):
        if key == "title":
            return self.title
        elif key == "author":
            return self.author
        elif key == "num_pages":
            return self.num_pages
        return "Invalid Keyword"


book1 = Book("Shadow Slave", "Guilty 3", 660)
book2 = Book("The Author POV", "Entrail_J", 8_778)
book3 = Book("Mushoku Tensei", "Rifujin", 293)
book4 = Book("Martial World", "Cocooned Cow", 22_544)
book5 = Book("Throne of Magical Arcana", "Cuttlefish", 7_565)
book6 = Book("Mushoku Tensei", "Rifujin", 277)

print(f" {book1}\n {book2}\n {book3}\n {book4}\n {book5}\n {book6}\n")
print(book3 == book6)
print(book2 == book6)
print(book1 < book5)
print(book4 > book1)
print(book3 + book6)
print("Tensei" in book6)
print(book1["title"])