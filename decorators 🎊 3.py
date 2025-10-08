from functools import wraps

def singleton(cls):
    """
    Class decorator that ensures only one instance of `cls` ever exists.
    """
    instances = {}

    @wraps(cls)  # Preserve metadata of the original class
    def get_instance(*args, **kwargs):
        if cls not in instances:
            # First time: actually create and store the only instance
            instances[cls] = cls.__original__(*args, **kwargs)
        return instances[cls]

    # Keep a reference to the original class constructor so we can call it:
    cls.__original__ = cls
    return get_instance

# Usage example:
@singleton
class PirateKing:
    def __init__(self, name: str):
        self.name = name

# Demo:
if __name__ == "__main__":
    pk1 = PirateKing("Gol D. Roger")
    pk2 = PirateKing("Edward Newgate")

    print(pk1 is pk2)           # True: only one object
    print(pk1.name, pk2.name)   # Both print "Gol D. Roger"
    print(pk1)
    print(pk2)





from functools import wraps

def requires_role(role):
    def decorator(fn):
        @wraps(fn)
        def wrapper(user, *args, **kwargs):
            if user.role != role:
                raise PermissionError(f"{user} lacks {role}")
            return fn(user, *args, **kwargs)
        return wrapper
    return decorator

@requires_role("admin")
def delete_user(user, user_id):
    print(f"{user} deleted {user_id}")

# A simple User class for demonstration
class User:
    def __init__(self, name, role):
        self.name = name
        self.role = role
    def __repr__(self):
        return f"<User name={self.name!r} role={self.role!r}>"

if __name__ == "__main__":
    admin_user = User("alice", "admin")
    regular_user = User("bob", "user")

    print(admin_user)
    print(regular_user)

    # Works:
    delete_user(admin_user, 42)
    # Output: <User name='alice' role='admin'> deleted 42

    # Fails:
    try:
        delete_user(regular_user, 99)
    except PermissionError as e:
        print("Error: PermissionError", e)
    #delete_user(regular_user, 99)
    # Raises:
    # PermissionError: <User name='bob' role='user'> lacks admin






from functools import wraps

def log_calls(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        print(f"Calling {fn.__name__} with args={args}, kwargs={kwargs}")
        result = fn(*args, **kwargs)
        print(f"{fn.__name__} returned {result}")
        return result
    return wrapper

import time
from functools import wraps

def timeit(fn):
    @wraps(fn)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = fn(*args, **kwargs)
        elapsed = time.perf_counter() - start
        print(f"{fn.__name__} took {elapsed:.6f}s")
        return result
    return wrapper


@log_calls
@timeit
def compute_sum(n):
    return sum(i * i for i in range(n))

print(compute_sum(100000))







from functools import wraps

def retry(times):
    def decorator(fn):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            attempts = 0
            while attempts < times:
                try:
                    return fn(*args, **kwargs)
                except Exception as e:
                    attempts += 1
                    print(f"Attempt {attempts}/{times} failed with error: {e}")
                    if attempts == times:
                        raise
            return None
        return wrapper
    return decorator

counter = {'count': 0}

@retry(3)
def sometimes_fails():
    counter['count'] += 1
    if counter['count'] < 3:
        raise ValueError("Not yet!")
    return "Success on attempt " + str(counter['count'])

print(sometimes_fails())
# Output:
# Attempt 1/3 failed with error: Not yet!
# Attempt 2/3 failed with error: Not yet!
# 'Success on attempt 3'
