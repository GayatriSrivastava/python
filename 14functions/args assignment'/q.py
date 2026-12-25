#ques1
def multiply_all(*args):
    result = 1
    for num in args:
        result = result * num
    return result
print(multiply_all(2, 3, 4))
print(multiply_all())
#ques2
def print_profile(**kwargs):
    for key, value in kwargs.items():
        print(key, value)
print_profile(name="Ravi", age=21, course="CSE")
#ques3
def make_message(name, /, *, greeting="Hello"):
    print(greeting, name)
make_message("Ravi")
make_message("Ravi", greeting="Welcome")
# Invalid calls:
# make_message(name="Ravi")
# make_message("Ravi", "Welcome")
#ques4
def add(a, b, c):
    print(a + b + c)
values = [4, 5, 6]
add(*values)
#ques5
def print_person(name, age):
    print(name, age)
person = {"name": "Ravi", "age": 21}
print_person(**person)
#ques6
def add_numbers(a, b):
    """
    Adds two numbers.
    Parameters: a and b
    Returns: The sum of a and b.
    """
    return a + b
print(add_numbers(10, 20))
#ques7
def rectangle_area(length: float, width: float) -> float:
    return length * width
print(rectangle_area(5, 4))
#ques8
def add_values(a: int, b: int) -> int:
    return a + b
print(add_values("Hello", "World"))
#ques9
def show_name(name):
    print(name)
person = {"name": "Ravi"}
# Invalid call:
# show_name("Amit", **person)
#ques10
def show_values(*args):
    print(args)
values = [4, 5, 6]
show_values(*values)




for i in range (1,8,2)
print(i)