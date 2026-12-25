#1
def display():
    city="Ahmedabad"
    print(city)
display()

#2
school="CodingGita"
def display_school():
    print(school)
display_school()

#3
if True:
    x=10
print(x)

#4
for i in range(5):
    x=i
print(x)

#5
#Scope: Where a variable can be accessed.
#Lifetime: How long a variable exists in memory.

#11
def outer():
    count=0
    def inner():
        nonlocal count
        count+=1
        return count
    return inner
counter=outer()
print(counter())
print(counter())
print(counter())

#12
x=1
def outer():
    x=2
    def inner():
        x=3
        print(x)
    inner()
    print(x)
outer()
print(x)

#13
for i in range(3):
    pass
print(i)
x=10
result=[x for x in range(3)]
print(x)

#14
def outer():
    x=10
    def inner():
        print(x)
    return inner
result=outer()
result()

#15
numbers=[1,2,3]
text="hello"
total=100
print(list(text))
print(sum(numbers))
print(str(total))