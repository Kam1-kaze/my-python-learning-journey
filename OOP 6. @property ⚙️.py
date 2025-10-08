class User:
    def __init__(self, first, last):
        self.first = first
        self.last = last

    @property
    def fullname(self):
        return f"{self.first} {self.last}"

u = User("Jane", "Doe")
print(u.fullname)      # Jane Doe
u.fullname = "X Y"     # AttributeError: can't set attribute






class Rectangle:
    def __init__(self, w, h):
        self.width, self.height = w, h

    @property
    def area(self):
        return self.width * self.height





class Celsius:
    def __init__(self, temp=0):
        self._temp = temp

    @property
    def temp(self):
        return self._temp

    @temp.setter
    def temp(self, value):
        if value < -273.15:
            raise ValueError("Below absolute zero!")
        self._temp = value

    @temp.deleter
    def temp(self):
        print("Deleting temperature")
        del self._temp

c = Celsius(25)
print(c.temp)   # 25
c.temp = 100    # OK
# c.temp = -300 # ValueError
del c.temp      # prints "Deleting temperature"







class Rectangle:

    def __init__(self, width: int, height: int) -> None:
        #self._width = None
        self._width = width
        #self._height = None
        self._height = height

    @property
    def width(self):
        return f"{self._width}cm"

    @property
    def height(self):
        return f"{self._height}cm"

    @width.setter
    def width(self, new_width):
        if new_width < 0:
            print("Width must be greater than zero")
        else:
            self._width = new_width

    @height.setter
    def height(self, new_height):
        if new_height < 0:
            print("Height must be greater than zero")
        else:
            self._height = new_height

    @width.deleter
    def width(self):
        del self._width
        print("Width has been deleted")

    @height.deleter
    def height(self):
        del self._height
        print("Height has been deleted")

rectangle = Rectangle(3, 4)
#rectangle.width = -1
print(rectangle.width)
print(rectangle.height)
del rectangle.height





class Data:
    def __init__(self):
        self._heavy = None

    @property
    def heavy(self):
        if self._heavy is None:
            print("Computing heavy data…")
            self._heavy = sum(i*i for i in range(10_000))
        return self._heavy

d = Data()
print(d.heavy)  # computes once
print(d.heavy)  # uses cache, no recompute





class Temperature:
    def __init__(self, unit: str, temp: int =0,):
        self._unit = unit.upper()
        self._temp = temp

    @property
    def temp(self):
        if self._unit == "C":
            return f"The temperature in Celsius is {self._temp:.1f}°C"
        elif self._unit == "F":
            return f"The temperature in Fahrenheit is {self._temp:.1f}°F"
        else:
            return None

    @temp.setter
    def temp(self, value):
        if value < -273.15 and self._unit == "C":
            raise ValueError("Below absolute zero!")
        elif value < -459.67 and self._unit == "F":
            raise ValueError("Below absolute zero!")
        self._temp = value

    @property
    def to_c(self):
        if self._unit == "C":
            return f"In Celsius {(self._temp - 32) * 0.556:.1f}°C"
        else:
            return None

    @property
    def to_f(self):
        if self._unit == "C":
            return f"In Fahrenheit {(self._temp * 1.8) + 32:.1f}°F"
        else:
            return None

    @temp.deleter
    def temp(self):
        print("Deleting temperature")
        del self._temp

temp1 = Temperature("c")
print(temp1.temp)
print(temp1.to_f)
del temp1.temp






from enum import Enum
# Import Python’s Enum base class so we can define a closed set of units.

class Unit(Enum):
    # Define an enumeration for our allowed temperature units.
    C = "C" #Unit("C")
    # Unit.C represents Celsius.
    F = "F" #Unit("F")
    # Unit.F represents Fahrenheit.

class Temperature:
    def __init__(self, unit, temp: float = 0.0):
        # Normalize and validate unit
        if isinstance(unit, str):
            unit = unit.upper()
            try:
                unit = Unit(unit)
            except ValueError:
                raise ValueError(f"Unknown unit '{unit}', must be 'C' or 'F'")
        elif not isinstance(unit, Unit):
            raise TypeError("unit must be a Unit enum or 'C'/'F' string")

        self._unit = unit
        # Use the setter to apply validation
        self._temp = None
        self.temp = temp

    @property
    def temp(self) -> float:
        """The raw temperature value."""
        return self._temp

    @temp.setter
    def temp(self, value: float):
        """Validate against absolute zero, per unit."""
        if self._unit is Unit.C and value < -273.15:
            raise ValueError("Temperature below absolute zero in Celsius!")
        if self._unit is Unit.F and value < -459.67:
            raise ValueError("Temperature below absolute zero in Fahrenheit!")
        self._temp = float(value)

    @property
    def formatted(self) -> str:
        """A nicely formatted temperature string, with unit symbol."""
        symbol = "°C" if self._unit is Unit.C else "°F"
        return f"{self._temp:.1f}{symbol}"

    @property
    def to_c(self) -> float:
        """Convert Fahrenheit → Celsius. Raise if already Celsius."""
        if self._unit is Unit.C:
            raise AttributeError("Already in Celsius; cannot convert.")
        # (F − 32) × 5/9
        return (self._temp - 32) * 5/9

    @property
    def to_f(self) -> float:
        """Convert Celsius → Fahrenheit. Raise if already Fahrenheit."""
        if self._unit is Unit.F:
            raise AttributeError("Already in Fahrenheit; cannot convert.")
        # C × 9/5 + 32
        return self._temp * 9/5 + 32

# ----- Practice Demo -----
if __name__ == "__main__":
    # Celsius example
    c = Temperature("C", 25)
    print("Raw:", c.temp)            # 25.0
    print("Formatted:", c.formatted) # 25.0°C
    print("To Fahrenheit:", f"{c.to_f:.1f}°F")  # 77.0°F

    # Fahrenheit example
    f = Temperature(Unit.F, 77)
    print("\nRaw:", f.temp)          # 77.0
    print("Formatted:", f.formatted) # 77.0°F
    print("To Celsius:", f"{f.to_c:.1f}°C")     # 25.0°C

    # Attempting invalid operations
    try:
        print(c.to_c)
    except AttributeError as e:
        print("\nError converting C→C:", e)

    try:
        f.temp = -500  # Below absolute zero in °F
    except ValueError as e:
        print("Error setting too-low °F:", e)
