class Guard:
    count = 0
    def __init__(self)-> None:
        Guard.count += 1

    @classmethod
    def how_many(cls) -> str:
        return f"We have {cls.count} guards on duty"

    @classmethod
    def retire_one(cls) -> None:
        if cls.count > 0:
            cls.count -= 1


guard1 = Guard()
guard2 = Guard()
guard3 = Guard()
guard4 = Guard()
print(Guard.how_many())

# Now retire one:
Guard.retire_one()
print(Guard.count)   # Outputs: 2

# You can also call it on an instance (since it's a classmethod):
Guard.retire_one()
print(Guard.count)   # Outputs: 1

# If you retire when count is zero, nothing happens:
Guard.retire_one()
Guard.retire_one()
Guard.retire_one()   # count stays at 0, won’t go negative
print(Guard.count)   # Outputs: 0





class Kingdom:
    def __init__(self, name: str, founded_year: int) -> None:
        self.name = name
        self.founded_year = founded_year

    @classmethod
    def from_string(cls, data: str) -> "Kingdom":
        """
        Create a Kingdom from a string in the format "Name-Year",
        e.g. "Westeros-2025".
        """
        try:
            name_part, year_part = data.split("-")
            year = int(year_part)
        except ValueError:
            raise ValueError(f"Invalid format for Kingdom: {data!r}. Expected 'Name-Year'")
        return cls(name_part, year)

    def __str__(self) -> str:
        return f"Kingdom of {self.name}, founded in {self.founded_year}"

# Demonstration
if __name__ == "__main__":
    # Direct constructor
    gondor = Kingdom("Gondor", 3320)
    print(gondor)   # → Kingdom of Gondor, founded in 3320

    raw_data = [
        "Gondor-3320",  # Valid
        "Westeros-2025",  # Valid
        "Atlantis2025",  # Missing hyphen
        "Moria-NotAYear",  # Non-numeric year
        "Rohan-3019"  # Valid
    ]

    kingdoms = []
    for entry in raw_data:
        try:
            # Q1: We use from_string() to parse every entry
            k = Kingdom.from_string(entry)
        except ValueError as e:
            # Q2: We catch malformed entries and report them cleanly
            print("Error parsing entry:", e)
        else:
            kingdoms.append(k)

    print("\nSuccessfully parsed kingdoms:")
    for k in kingdoms:
        print("  ", k)






class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    @classmethod
    def square(cls, side_length):
        return cls(side_length, side_length)

# Practice:
# a) Create a square of side 5 using Rectangle.square().
# b) Verify width == height == 5.

p = Rectangle.square(5)
print(p.width == p.height)
print(p.width)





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