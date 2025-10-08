from functools import wraps

def strength_buff(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        damage = func(*args, **kwargs)
        print("💪 Strength Buff activated! x2 Damage!")
        return damage * 2
    return wrapper

def speed_buff(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        damage = func(*args, **kwargs)
        print("⚡ Speed Buff activated! +10 Damage!")
        return damage + 10
    return wrapper

# Combo 1: Strength then Speed
@speed_buff
@strength_buff
def attack_one():
    return 50

# Combo 2: Speed then Strength
@strength_buff
@speed_buff
def attack_two():
    return 50

print("Attack One Damage:", attack_one())
print()
print("Attack Two Damage:", attack_two())






from functools import wraps

def element(type):

    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            title = {
                "fire": "🔥 Fire Mage",
                "ice": "❄️ Ice Mage",
                "wind": "🌪️ Wind Sage",
                "lightning": "⚡ Thunder Caller"
            }.get(type.lower(), "🧙 Mage")
            name = func(*args, **kwargs)
            return f"{title} {name}"
        return wrapper
    return decorator

@element("FIRE")
def fire_spell():
    return "Natsu"

@element("Ice")
def ice_spell():
    return "Grey"

@element("lightning")
def lightning_spell():
    return "Laxus"

@element("Water")
def water_spell():
    return "Rudeus"

print(fire_spell())
print(ice_spell())
print(lightning_spell())
print(water_spell())





from functools import wraps

def memoize(func):
    """
    Decorator that caches results of calls to func,
    so repeated calls with the same arguments are fast.
    """
    cache = {}
    @wraps(func)
    def wrapper(n):
        if n in cache:
            return cache[n]
        result = func(n)
        cache[n] = result
        return result
    return wrapper

@memoize
def fib(n):
    """Naïve recursive Fibonacci—now memoized."""
    if n < 2:
        return n
    return fib(n-1) + fib(n-2)

# Demo
if __name__ == "__main__":
    import time

    start = time.perf_counter()
    result = fib(35)
    mid = time.perf_counter()
    print(f"fib(35) = {result} (computed in {mid - start:.6f}s)")

    # Second call is instant
    start2 = time.perf_counter()
    result2 = fib(35)
    end2 = time.perf_counter()
    print(f"fib(35) again = {result2} (computed in {end2 - start2:.6f}s)")







import time
from functools import wraps

def memoize(func):
    """Decorator that caches a function’s return values by argument."""
    cache = {}
    @wraps(func)
    def wrapper(n):
        if n in cache:
            return cache[n]
        result = func(n)
        cache[n] = result
        return result
    wrapper.cache = cache  # 👈 Exposing the cache here
    return wrapper

# Naïve recursive Fibonacci (exponential time)
def fib_naive(n: int) -> int:
    if n < 2:
        return n
    return fib_naive(n-1) + fib_naive(n-2)

# Memoized Fibonacci (linear time)
@memoize
def fib(n: int) -> int:
    if n < 2:
        return n
    return fib(n-1) + fib(n-2)

def timed(func, arg):
    start = time.perf_counter()
    result = func(arg)
    elapsed = time.perf_counter() - start
    return result, elapsed

if __name__ == "__main__":
    N = 35

    # Warm up the memoized version so its cache is empty at start
    # (not strictly necessary but ensures fair timing)
    #fib.cache = {}  # clear cache if needed
    fib.cache.clear() # best way instead fib.cache = {}
    #fib = memoize(fib.__wrapped__) if wrapper.cache = cache, isn't stated

    # Time the naïve version
    print(f"Computing fib_naive({N})...")
    result_naive, time_naive = timed(fib_naive, N)
    print(f"Result: {result_naive} (took {time_naive:.4f} s)")

    # Time the memoized version
    print(f"\nComputing fib({N}) with memoization...")
    result_memo, time_memo = timed(fib, N)
    print(f"Result: {result_memo} (took {time_memo:.4f} s)")

    # Show speed‐up
    speedup = time_naive / time_memo if time_memo > 0 else float("inf")
    print(f"\nSpeed-up: fib_naive / fib = {speedup:.1f}× faster")






# Global list that will hold registered races
races = []

def register_race(cls):
    """
    Class decorator that registers each decorated class by appending it
    to the global `races` list, then returns the class unchanged.
    """
    races.append(cls)
    return cls

# Use the decorator on multiple classes:
@register_race
class Elf:
    pass

@register_race
class Dwarf:
    pass

@register_race
class Hobbit:
    pass

# Demo:
if __name__ == "__main__":
    # All decorated classes should now appear in `races`
    print("Registered races:", [race.__name__ for race in races])
    # Output: Registered races: ['Elf', 'Dwarf', 'Hobbit']
