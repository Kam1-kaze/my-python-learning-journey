class TreasureChest:
    def __init__(self,treasure: str) -> None:
        self.treasure = treasure

    @staticmethod
    #This is a bad way of application of a staticmethod

    def describe():
        contains: list = ["gold", "jewels","Sea-King scales"]
        print(f"The {one_piece.treasure} Contains: {contains}")

one_piece = TreasureChest("One Piece")

TreasureChest.describe()
one_piece.describe()

# for that reason this code can't run well
other = TreasureChest("Shanks’s Hoard")
other.describe()

#proper methods

#staticmethod
class TreasureChest:
    @staticmethod
    def describe(treasure_name: str) -> None:
        contains = ["gold", "jewels", "Sea-King scales"]
        print(f"The {treasure_name} contains: {contains}")

# Now this works for any name:
TreasureChest.describe("One Piece")
TreasureChest.describe("Shanks’s Hoard")


#instancemethod
class TreasureChest:
    def __init__(self, treasure: str) -> None:
        self.treasure = treasure

    def describe(self) -> None:
        contains = ["gold", "jewels", "Sea-King scales"]
        print(f"The {self.treasure} contains: {contains}")

# Usage:
one_piece = TreasureChest("One Piece")
one_piece.describe()

hoard = TreasureChest("Shanks’s Hoard")
hoard.describe()


#classmethod
class TreasureChest:
    treasure_name = "One Piece"

    @classmethod
    def describe(cls) -> None:
        contains = ["gold", "jewels", "Sea-King scales"]
        print(f"The {cls.treasure_name} contains: {contains}")

# Usage:
TreasureChest.describe()






class Temperature:
    @staticmethod
    def to_celsius(f):
        return f"{(f - 32) * 5 / 9:.2f}"

    @staticmethod
    def to_fahrenheit(c):
        return c * 9 / 5 + 32

# Practice:
# a) Convert 100°F to Celsius.
# b) Convert 0°C to Fahrenheit.

print(Temperature.to_celsius(100))
print(Temperature.to_fahrenheit(0))





class NephisCohort:
    cohort = "Nephis Cohort"
    members = 0
    total_core = 0

    def __init__(self, name: str, role: str, core: int) -> None:
        self.name = name
        self.role = role
        self.core = core
        NephisCohort.members += 1
        NephisCohort.total_core += core

    def get_info(self, second_role):
        if second_role:
            return f"""
Name: {self.name}
Role: {self.role}
Second Role: {second_role}"""
        else:
            return f"""
Name: {self.name}
Role: {self.role}
Second Role: {second_role}"""

    @staticmethod
    def valid_member(name: str):
       valid_member = ["Nephis", "Cassie", "Sunny", "Effie", "Kai", "Caster", "Jet"]
       #valid_member = [_.lower() for _ in valid_member]
       return name in valid_member

    @classmethod
    def total_members(cls):
        return f"\nTotal members in {cls.cohort}: {cls.members}\n"

    @classmethod
    def average_core(cls):
        return f"Average core number {round(cls.total_core/cls.members)}"


kai = NephisCohort("Kai", "Long-range DMG", 1)
sunny = NephisCohort("Sunny", "Scout", 7)
cassie = NephisCohort("Cassie", "Seer", 1)
nephis = NephisCohort("Nephis", "Main DMG-dealer", 7)
effie = NephisCohort("Effie", "Tanker", 1)
jet = NephisCohort("Jet", "Mid-rang DMG", 1)
caster = NephisCohort("Caster", "2nd DMG-dealer", 1)

print(kai.get_info(None))
print(sunny.get_info("assassin"))
print()
print(NephisCohort.valid_member("Mordret"))
print(NephisCohort.total_members())
print(NephisCohort.average_core())