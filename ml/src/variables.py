# Variables, Strings, Numbers (JS → Python)
# VARIABLES — let/const/var লাগে না
name = "Juwel"           # const name = "Juwel"
age = 28                  # const age = 28
is_developer = True       # const isDeveloper = true (capital T!)
price = 9.99
nothing = None            # null

# STRINGS — f-string = template literal
greeting = f"Hello {name}"  # `Hello ${name}`
long_text = """
Line 1
Line 2
"""
print(len(name))            # name.length
print(name.upper())         # name.toUpperCase()
print(name.replace("J","j")) # name.replace()

# NUMBERS
print(10 // 3)   # 3 — integer division
print(10 % 3)    # 1 — modulo
print(2 ** 8)    # 256 — exponent (JS: Math.pow)
print(round(3.14159, 2))  # 3.14