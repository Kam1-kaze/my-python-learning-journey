class Pirate:
    crew = "Straw Hats"

    def __init__(self, name):
        self.name = name

pirate1 = Pirate("Luffy")
pirate2 = Pirate("Zoro")

print(pirate1.name)
print(pirate1.crew)
print(pirate2.crew)
print(Pirate.crew)

Pirate.crew = "Red Hair Pirates"
pirate1.name = "Nami"
print(pirate1.name)
print(pirate1.crew)  # Red Hair Pirates
print(pirate2.crew)  # Red Hair Pirates

pirate1.crew = "Merry Go"   # creates an instance attribute
print(pirate1.crew)         # Merry Go       (instance-level)
print(pirate2.crew)         # Red Hair Pirates (still class-level)
print(Pirate.crew)          # Red Hair Pirates





class Pirate:
    crew = "Straw Hats"
    crew_list = []           # class variable for shared roster

    def __init__(self, name):
        self.name = name
        Pirate.crew_list.append(name)

# Now every new Pirate adds themselves to the shared crew_list
Pirate("Luffy")
Pirate("Zoro")
print(Pirate.crew_list)  # ['Luffy', 'Zoro']






class Animal:
    def __init__(self, name,alive):
        self.name = name
        self.alive = alive

    def eat(self):
        print(f"{self.name} is eating")

    def sleep(self):
        print(f"{self.name} is sleeping")

    def is_alive(self):
        if self.alive:
            print(f"{self.name} is alive")
        else:
            print(f"{self.name} is dead")

class Dog(Animal):
    def speak(self):
        print(f"{self.name} Woof")

class Cat(Animal):
    def speak(self):
        print(f"{self.name} Meows")

class Mouse(Animal):
    def speak(self):
        print(f"{self.name} Squeaks")

dog = Dog("Scooby",True)
cat = Cat("Tom",True)
mouse = Mouse("Jerry",True)

print(dog.name)
print(cat.name)
print(mouse.name)
print(dog.alive)
print(cat.alive)
print(mouse.alive)
dog.eat()
cat.eat()
mouse.eat()
dog.sleep()
cat.sleep()
mouse.sleep()
dog.speak()
cat.speak()
mouse.speak()
dog.is_alive()
cat.is_alive()
mouse.is_alive()





class Character:
    """Base class for any character."""
    def __init__(self, name: str) -> None:
        self.name = name

    def greet(self) -> None:
        print(f"Ahoy, I am {self.name}!")

class Pirate(Character):
    """A pirate, with a bounty and the ability to plunder."""
    def __init__(self, name: str, bounty: int) -> None:
        super().__init__(name)
        if bounty < 0:
            raise ValueError("Bounty must be non‑negative")
        self.bounty = bounty

    def plunder(self) -> None:
        print(f"{self.name} plunders with a bounty of {self.bounty:,} berries!")

    def greet(self) -> None:
        super().greet()
        print("Let’s sail!")

    def __str__(self) -> str:
        return f"{self.name} (Bounty: {self.bounty:,})"

# Demo
pirate = Pirate("Luffy", 3_000_000_000)
print(pirate)       # Luffy (Bounty: 3000000000)
pirate.greet()      # Ahoy... / Let’s sail!
pirate.plunder()    # Luffy plunders...






class SwordFighter:
    def attack(self):
        print("Swing sword!")

class Shooter:
    def attack(self):
        print("Fire bullet!")

class PirateNinja(Shooter, SwordFighter): #class PirateNinja(SwordFighter, Shooter):
    pass
    #def attack(self):
           # super().attack()  # calls SwordFighter or Shooter based on MRO
           # Shooter.attack(self)  # manually call the other


fighter = PirateNinja()
fighter.attack()
print(PirateNinja.__mro__) #import inspect
                           #print(inspect.getmro(PirateNinja))
                           # or
                           #help(PirateNinja)
                           #Both will show you the same lookup chain,
                           # which is very handy in more complex hierarchies.




class ShadowSlave:
    cohort = "Nephis Cohort"
    members = 0
    def __init__(self, name: str,
                 alive: bool,
                 gender: str,
                 true_name: str,
                 rank: str,
                 aspect_rank: str,
                 flaw: str,
                 core_class: str,
                 soul_core: str,
                 title: str,
                 other_abilities: bool) -> None:

        self.soul_core = soul_core
        self.name = name
        self.alive = alive
        self.gender = gender
        self.true_name = true_name
        self.rank = rank
        self.aspect_rank = aspect_rank
        self.flaw = flaw
        self.core_class = core_class
        self.soul_core = soul_core
        self.title = title
        self.other_abilities = other_abilities
        ShadowSlave.members += 1

member1 = ShadowSlave("Sunny", True,"Male","Lost From light{former}",
                      "Supreme","Divine", "Clear Conscience", "Titan",
                      "{7/7}", "Lord Of Shadows", True)

member2 = ShadowSlave("Nephis", True, "Female","Changing Star",
                      "Supreme","Divine", "Pristine Soul", "Titan",
                      "{7/7}", "Lady Changing Star of the Immortal Flame clan",
                      True)

member3 = ShadowSlave("Cassie", True, "Female","Songs Of The Fallen",
                      "Transcendent","Supreme", "She lost her sight", "Beast",
                      "{1/7}", "Saint Cassie",True)

member4 = ShadowSlave("Caster",False, "Male","None","Aspirant",
                      "Ascended","His Aspect Ability shortens his lifespan every time he uses it",
                      "Beast","{1/7}", "None",False)

member5 = ShadowSlave("Effie", True, "Female","Raised by Wolves",
                      "Transcendent","Transcendent", "Enhances all her physical needs.",
                      "Beast","{1/7}", "War Beast",False)

member6 = ShadowSlave("Kai", True, "Male","Nightingale", "Transcendent",
                      "Ascended","He can tell when someone is lying to him.",
                      "Beast","{1/7}","Saint Nightingale",False)

member7 = ShadowSlave("Jet", True, "Female","None", "Transcendent",
                      "Supreme","you are dead.", "Beast","{1/7}",
                      "Soul Reaper",False)

print(f"\nThere are/were {ShadowSlave.members} is {ShadowSlave.cohort}")
print("They are as follows\n")
for member in (member1, member2, member3, member4, member5, member6, member7):
    print("*" * 20)
    print(f"""{member.name}
            {'Status: alive' if member.alive else 'Status: Dead'}
             Gender: {member.gender}
             True Name: {member.true_name}
             Rank: {member.rank}
             Aspect Rank: {member.aspect_rank}
             Flaw: {member.flaw}
             Class: {member.core_class}
             Soul Cores: {member.soul_core}
             Title: {member.title}
             Other Abilities: {'Yes' if member.other_abilities else 'None'}""")






#VERSION TWO
from dataclasses import dataclass, field

@dataclass
class ShadowSlave:
    name: str
    alive: bool
    gender: str
    true_name: str
    rank: str
    aspect_rank: str
    flaw: str
    core_class: str
    soul_core: str
    title: str
    has_other_abilities: bool

    cohort: str = field(init=False, default="Nephis Cohort")
    members: classmethod = 0

    def __post_init__(self):
        type(self).members += 1

    def __str__(self):
        status = "Alive" if self.alive else "Dead"
        other = "Yes" if self.has_other_abilities else "No"
        return (
            (f"""{self.name}
            {status}
             Gender: {self.gender}
             True Name: {self.true_name}
             Rank: {self.rank}
             Aspect Rank: {self.aspect_rank}
             Flaw: {self.flaw}
             Class: {self.core_class}
             Soul Cores: {self.soul_core}
             Title: {self.title}
             Other Abilities: {other}""")
        )

# Instantiate
members = [
    ShadowSlave("Sunny", True, "Male", "Lost From Light", "Supreme", "Divine",
                "Clear Conscience", "Titan", "{7/7}", "Lord of Shadows", True),
ShadowSlave("Nephis", True, "Female","Changing Star",
                      "Supreme","Divine", "Pristine Soul", "Titan",
                      "{7/7}", "Lady Changing Star of the Immortal Flame clan",
                      True),
ShadowSlave("Cassie", True, "Female","Songs Of The Fallen",
                      "Transcendent","Supreme", "She lost her sight", "Beast",
                      "{1/7}", "Saint Cassie",True),
ShadowSlave("Caster",False, "Male","None","Aspirant",
                      "Ascended","His Aspect Ability shortens his lifespan every time he uses it",
                      "Beast","{1/7}", "None",False),
ShadowSlave("Effie", True, "Female","Raised by Wolves",
                      "Transcendent","Transcendent", "Enhances all her physical needs.",
                      "Beast","{1/7}", "War Beast",False),
ShadowSlave("Kai", True, "Male","Nightingale", "Transcendent",
                      "Ascended","He can tell when someone is lying to him.",
                      "Beast","{1/7}","Saint Nightingale",False),
ShadowSlave("Jet", True, "Female","None", "Transcendent",
                      "Supreme","you are dead.", "Beast","{1/7}",
                      "Soul Reaper",False)
]

print(f"\nTotal members in {ShadowSlave.cohort}: {ShadowSlave.members}\n")
for m in members:
    print("*" * 20)
    print(m)
    print()





# 1) Define the multilevel classes

class Base:
    # Class variable: shared across all subclasses and instances
    shared_items = []

class Mid(Base):
    # No extra code needed here for this challenge
    pass

class Top(Mid):
    def __init__(self, name):
        # Instance attribute unique to each Top object
        self.name = name
        self.personal_items = []

    def show_state(self):
        print(f"{self.name!r}: shared_items = {Base.shared_items}")
        print(f"{self.name!r}: personal_items = {self.personal_items}")
        print("-" * 40)


# 2) Create two instances of Top

t1 = Top("FirstHero")
t2 = Top("SecondHero")

# Initial state (both see the same shared_items list, but have their own personal_items)
print("Initial state:")
t1.show_state()
t2.show_state()

# 3) Modify the class variable via Base
Base.shared_items.append("Magic Ring")

print("After appending 'Magic Ring' to Base.shared_items:")
t1.show_state()
t2.show_state()

# 4) Modify the class variable via one instance
t1.shared_items.append("Elven Cloak")

print("After t1.shared_items.append('Elven Cloak'):")
t1.show_state()
t2.show_state()

# 5) Modify only t1’s personal_items (the instance variable)
t1.personal_items.append("Sting Sword")

print("After t1.personal_items.append('Sting Sword'):")
t1.show_state()
t2.show_state()






class Jobless:
    def work(self):
        print("Working hard!")

class Reincarnated(Jobless):
    def work(self):
        super().work()
        print("Rudeus Greyrat at your services")

mc = Reincarnated()

mc.work()