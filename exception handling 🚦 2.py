from typing import Set

# 1. Define the valid races set
valid_races: Set[str] = {"Elf", "Hobbit", "Man"}

def check_race(name: str) -> str:
    """
    Validate that `name` is one of the Middle-earth races.
    Raise KeyError if not.
    """
    if name not in valid_races:
        raise KeyError(f"Invalid race: {name!r}. Valid options are {sorted(valid_races)}")
    return name

def prompt_race() -> str:
    """
    Prompt the user until they enter a valid race.
    Returns the validated race name.
    """
    while True:
        user_input = input("Choose your race (Elf, Hobbit, Man): ").strip().title()
        try:
            race = check_race(user_input)
            print(f"You have chosen: {race}")
            return race
        except KeyError as e:
            print(e)
            print("Please try again.\n")

if __name__ == "__main__":
    prompt_race()
