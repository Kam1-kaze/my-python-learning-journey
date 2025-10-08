# Third work
# Maths problem gotten from hidden facts in ssce mathematics.
# page 234, question 2004/26 (NOV).

import math

# Area of shaded portion = area of sector PQR - area of semicircle PRO

X = float(input("what is the angle: "))
r = float(input("what is radius of the semi circle: "))
R = float(input("what is radius of the sector PQR: "))

area_of_sector_PQR = round((X/360) * math.pi * pow(R, 2), 2)
area_of_semi_circle_PRO = round((0.5 * math.pi * pow(r, 2)), 2)

Area_of_shaded_portion = round((area_of_sector_PQR - area_of_semi_circle_PRO), 2)

print(f" the area of sector PQR is {area_of_sector_PQR}CM^2")
print(f" the area of semicircle PRO is {area_of_semi_circle_PRO}CM^2")
print(f" the Area of shaded portion is {Area_of_shaded_portion}CM^2")

# OR THIS
# Area_of_shaded_portion = round((X/360) * math.pi * pow(R, 2) - (0.5 * math.pi * pow(r, 2)), 2)
# print(f" the Area of shaded portion is {Area_of_shaded_portion}CM^2")


# Third work
# Maths problem gotten from hidden facts in ssce mathematics.
# page 234, question 1986/5.

#import math

# Area of shaded portion = Area of Circle - Area of Rectangle

#L = float(input("what is the length: "))
#W = float(input("what is the width: "))

#R = math.sqrt(pow(L, 2) + pow(W, 2))
#Area_of_Circle = math.pi * pow(R/2, 2)
#Area_of_Rectangle = L * W
#Area_of_shaded_portion = Area_of_Circle - Area_of_Rectangle

#print(f" the Radius of Circle is {R}CM")
#print(f" the Area of Circle is {round(Area_of_Circle, 2)}CM^2")
#print(f" the Area of Rectangle is {round(Area_of_Rectangle, 2)}CM^2")
#print(f" the Area of shaded portion is {round(Area_of_shaded_portion, 2)}CM^2")

# fourth work
# conversation


#Distance = float(input("what is distance covered: "))
#unit = input("what is the unit (miles,km,ft,in): ")

#if unit == "miles":
 #   Distance = Distance * 1.6
 #   unit = "km"
 #   print(f"the distance covered was {round(Distance, 3)}{unit}")
#elif unit == "km":
  #  Distance = Distance/1.6
   # unit = "miles"
#    print(f"the distance covered was {round(Distance, 3)}{unit}")
#elif unit == "ft":
#    Distance = Distance * 10
#    unit = "in"
#    print(f"the distance covered was {round(Distance, 3)}{unit}")
#elif unit == "in":
#    Distance = Distance * 2.54 * pow(10, -5)
#    unit = "km"
 #   print(f"the distance covered was {round(Distance, 3)}{unit}")
#else:
 #   print(f"your {unit} unit is either invalid or not in the system")