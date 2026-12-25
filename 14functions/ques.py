message="global"
def outer():
    global message
    message="enclosing"
    print(message)
    def inner():
        global message
        message=message+"added"
        print(message)
    inner()
print(message)
outer()
print(message)