"""
    OBJECTS
        (1) What is object?
        (2) Iterable objects & RANGE
        (3) DICTIONARY
        (4) Error handling system
"""

import array  # package/module
import math
from math import ceil
print('====== What is object?')
# An object has state and method properties
# Everythins is object in Python!

print(type("Hello World!"))
print(type(100))
print(type(True))
print(type(array))
print(type(math))

a = 97.7
# Paradigms > Functional programming & OOP
# OOP 4 concepts > Abstraction, Polymorphism, Inheritance, Encapsulation
result1 = math.ceil(a)  # CALL
print("result1:", result1)

result2 = ceil(98.7)
print("result2:", result2)


print("====== Error Handling System ======")
car_obj = dict(name="Toyota", year=2026, electric=True)
# result = car_obj["origin"]
# print("result", result)

try:
    print("passed here")
    # result = car_obj["origin"]
    # a = car_obj.speed
    result = car_obj["year"]
    print("result:", result)
# except (KeyError, AttributeError) as err:
#     print("Error:", err)
except Exception as err:
    print("General Error:", err)
else:
    print("Executed successfully without errors")
finally:
    print("Final closing logic")


# print(dir(__builtins__))
