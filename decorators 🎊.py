def log_call(func):
    def wrapper(*args, **kwargs):
        print(f"Calling {func.__name__} members and roles")
        func(*args, **kwargs)
    return wrapper

members_roles = {"Luffy": "Captain",
                 "Zoro": "Swordsman",
                 "Sanji": "Cook",
                 "Nami": "Navigator", "Usopp": "Sniper",
                 "Chopper": "Doctor",
                 "Robin": "Archaeologist",
                 "Franky": "Shipwright",
                 "Brook": "Musician",
                 "Jimbe": "Helmsman"}

@log_call
def strawhat(crew_list: dict):
    for members, roles in crew_list.items():
        print(f"{members:7}:  {roles}")

strawhat(members_roles)





import time
import random
from functools import wraps

def timeit(func):
    """Decorator that measures and prints the execution time of the function."""
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        end = time.perf_counter()
        elapsed = end - start
        print(f"{func.__name__!r} took {elapsed:.4f} seconds to execute.")
        return result
    return wrapper

# Example “spell” that takes a random amount of time to cast
@timeit
def cast_fireball():
    """Simulate casting a Fireball spell."""
    delay = random.random()  # random float in [0.0, 1.0)
    time.sleep(delay)
    print(f"🔥 Fireball cast in {delay:.3f} seconds!")

if __name__ == "__main__":
    # Cast the fireball several times to see varying timings
    for _ in range(3):
        cast_fireball()
        print("---")







import time
from functools import wraps

def timeit(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = fn(*args, **kwargs)
        elapsed = time.perf_counter() - start
        print(f"{fn.__name__} took {elapsed:.4f}s")
        return result
    return wrapper

@timeit
def waste_time(n):
    print("summing......")
    return sum(i*i for i in range(n))

# Usage:
print(waste_time(10_000_00))





from functools import wraps

def uppercase(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        result = fn(*args, **kwargs)
        if isinstance(result, str):
            return result.upper()
        return result
    return wrapper


@uppercase
def sentence():
    sen = input("Enter a sentence: ")
    return sen

res = sentence()
print(res)






from functools import wraps

def repeat(n):
    """
    Decorator factory that returns a decorator which repeats the
    decorated function n times per call.
    """
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for i in range(n):
                func(*args, **kwargs)
        return wrapper
    return decorator

# Test it on an attack function
@repeat(3)
def attack():
    print("Slash! ⚔️")

if __name__ == "__main__":
    attack()






from functools import wraps

# Global variable representing the current user’s role
current_role = "apprentice"

def requires_role(role_name):
    """
    Decorator factory: only allow the function to run
    if global current_role matches role_name.
    """
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            if current_role == role_name:
                return func(*args, **kwargs)
            else:
                print(f"Access denied: requires role '{role_name}', you are '{current_role}'.")
                return None
        return wrapper
    return decorator

# Example usage in a Wizard class
class Wizard:
    @requires_role("master")
    def read_secret_scroll(self):
        print("📜 You decipher the ancient scroll of Eldritch Power!")

# Demo
if __name__ == "__main__":
    wiz = Wizard()

    print("-- As apprentice --")
    wiz.read_secret_scroll()
    # → Access denied: requires role 'master', you are 'apprentice'.

    # Elevate to master
    current_role = "master"
    print("\n-- As master --")
    wiz.read_secret_scroll()
    # → 📜 You decipher the ancient scroll of Eldritch Power!
