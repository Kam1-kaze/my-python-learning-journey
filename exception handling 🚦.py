def get_age():
    try:
        age = input("How Old Are You? ").strip()
        age = int(age)
        if age < 0:
            raise ValueError("Age Can't Be Negative")
        return age
    except ValueError as e:
        print(f"Invalid input: {e}. Please try again.")
        return None

age = get_age()
print(f"You entered age = {age}")







class InsufficientFund(Exception):
    pass

class Balance:

    def __init__(self, balance: int = 0) -> None:
        self.balance = balance

    def withdrawal(self, amount: int):
        if amount > self.balance:
            raise InsufficientFund(f"Balance={self.balance}, withdrawal={amount}")
        self.balance -= amount
        return self.balance

acct = Balance(100)
try:
     new_balance = acct.withdrawal(150)
     print(f"New Balance: {new_balance}")
except InsufficientFund as e:
    print(f"Can't Withdraw: {e}")






from typing import Optional, Union

def safe_divide(a: Union[str, int], b: Union[str, int]) -> Optional[float]:
    """
    Safely divide a by b, returning None if input is invalid or b is zero.
    """
    try:
        # Convert inputs to integers if they aren't already
        a_val = int(a)
        b_val = int(b)
    except ValueError:
        print("Error: Both a and b must be integers.")
        return None

    try:
        result = a_val / b_val
    except ZeroDivisionError:
        print("Error: Division by zero is not allowed.")
        return None

    return result

# Demo
if __name__ == "__main__":
    print("2 / 0 →", safe_divide("2", "0"))      # None, prints error
    print("10 / 2 →", safe_divide(10, 2))        # 5.0
    print("a / 3 →", safe_divide("a", "3"))      # None, prints error
    print("5 / -2 →", safe_divide("5", "-2"))    # -2.5





from typing import Optional

def parse_int(s: str) -> Optional[int]:
    """
    Attempt to parse `s` into an integer.
    Returns the integer on success, or None (and prints an error) on failure.
    """
    try:
        value = int(s)
        return value
    except ValueError:
        print("Error: Invalid integer input.")
        return None

if __name__ == "__main__":
    print(parse_int("10"))   # 10
    print(parse_int("abc"))  # Error: Invalid integer input. \n None





from typing import Optional

def get_bounty() -> Optional[int]:
    """
    Prompt the user for Luffy's bounty until a valid integer is entered.
    Returns the integer bounty.
    """
    while True:
        user_input = input("Enter Luffy's bounty: ").strip()
        try:
            bounty = int(user_input)
            print(f"Luffy's bounty is {bounty}")
            return bounty
        except ValueError:
            print("That’s not a valid bounty! Please enter a whole number.")

if __name__ == "__main__":
    get_bounty()






def get_damage():

    while True:
        damage_input = input("Enter Damage: ").strip()
        try:
            damage = int(damage_input)
            if damage < 0:
                raise ValueError("Can't be negative")
            print(f"You Caused {damage} Damage")
            return damage
        except ValueError as e:
            print(f"Error: {e}")

if __name__ == "__main__":
    get_damage()







def get_damage():
    """
    Prompt the user for the damage amount until they enter
    a valid non-negative integer. Returns the integer.
    """
    while True:
        user_input = input("Enter damage: ").strip()

        # 1) Convert to integer
        try:
            damage = int(user_input)
        except ValueError:
            print("Error: Please enter a whole number.")
            continue

        # 2) Validate that it's non-negative
        if damage < 0:
            print("Error: Damage cannot be negative.")
            continue

        # 3) Success!
        print(f"You caused {damage} damage.")
        return damage

if __name__ == "__main__":
    get_damage()
