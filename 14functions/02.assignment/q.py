#ques20
def analyze_number(number):
    if number < 0:
        absolute = -number
    else:
        absolute = number
    if number % 2 == 0:
        even = True
    else:
        even = False
    digits = len(str(absolute))
    return absolute, even, digits

print(analyze_number(-246))


#ques21
def calculate_stats(a, b, c):
    smallest = min(a, b, c)
    largest = max(a, b, c)
    total = a + b + c
    return smallest, largest, total

print(calculate_stats(10, 20, 5))


#ques22
def make_sentence(subject, verb, object):
    return subject + " " + verb + " " + object

print(make_sentence(object="Python", subject="I", verb="love"))


#ques23
def apply_discount(price, discount=0):
    final_price = price - (price * discount / 100)
    return final_price

print(apply_discount(1000, 20))
print(apply_discount(1000))


#ques24
def calculate_pay(hours, rate=200, bonus=0):
    return hours * rate + bonus

print(calculate_pay(8))
print(calculate_pay(8, 300))
print(calculate_pay(8, bonus=500))
print(calculate_pay(8, rate=300, bonus=500))


#ques25
def get_coordinates(x=0, y=0):
    return x, y

print(get_coordinates())
print(get_coordinates(x=5))
print(get_coordinates(y=10))


#ques26
def compare(a, b):
    if a > b:
        result = "A is greater"
        difference = a - b
    elif b > a:
        result = "B is greater"
        difference = b - a
    else:
        result = "Equal"
        difference = 0
    return result, difference

print(compare(10, 5))
print(compare(3, 8))
print(compare(6, 6))


#ques27
def convert_temperature(value, scale="C"):
    if scale == "C":
        return (value * 9 / 5) + 32
    else:
        return (value - 32) * 5 / 9

print(convert_temperature(25))
print(convert_temperature(98.6, "F"))


#ques28
def calculate_result(marks, passing_marks=35):
    if marks >= passing_marks:
        return "Pass"
    else:
        return "Fail"

print(calculate_result(40))
print(calculate_result(30))
print(calculate_result(70, 75))


#ques29
def order_summary(item, quantity=1, price=100, delivery_fee=40):
    total = quantity * price + delivery_fee
    return total

print(order_summary("Pen"))
print(order_summary("Book", quantity=3, price=200))
print(order_summary("Bag", delivery_fee=20))