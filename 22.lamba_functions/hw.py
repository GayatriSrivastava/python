# 1
add = lambda a, b: a + b
print(add(10, 20))


# 2
square = lambda n: n ** 2
print(square(6))


# 3
cube = lambda n: n ** 3
print(cube(3))


# 4
even_odd = lambda n: "Even" if n % 2 == 0 else "Odd"
print(even_odd(7))


# 5
greater = lambda a, b: a if a > b else b
print(greater(45, 32))


# 6
celsius_to_fahrenheit = lambda c: (c * 9/5) + 32
print(celsius_to_fahrenheit(25))


# 7
string_length = lambda s: len(s)
print(string_length("Python"))


# 8
uppercase = lambda s: s.upper()
print(uppercase("hello world"))


# 9
last_character = lambda s: s[-1]
print(last_character("Coding"))


# 10
final_price = lambda price, discount: price - (price * discount / 100)
print(final_price(1000, 10))