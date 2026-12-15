#a = 100
# print("a:", a)
# message = "Hello world!"
# print(message)
# print("Hello world!")

# print("Python: Everything is object!")



# Dunder __builtins__, __init__
message = "Python: Everything is object!"
print(message)


result = type(message)
print("Result:", result)


""" 
    In Python, there are builtin tools:
        (1) TYPES > int, float, str, list, disc
        (2) FUNCTIONS > print(), len(), input(), type(), str(), int()
        (3) CONSTANTS > True, False, None
"""

print(dir(__builtins__))