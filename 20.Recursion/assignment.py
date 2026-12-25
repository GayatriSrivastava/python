#5
def countdown(n):
    if n==0:
        print("Done!")
        return
    print(n)
    countdown(n-1)
 
#6
def count_up(n):
    if n==0:
        return
    count_up(n-1)
    print(n)

#7
def sum_to(n):
    if n==0:
        return 0
    return n+sum_to(n-1)

#8
def factorial(n):
    if n==0:
        return 1
    return n*factorial(n-1)

#9
def digit_sum(n):
    if n==0:
        return 0
    return n%10+digit_sum(n//10)

#10
def power(base,exponent):
    if exponent==0:
        return 1
    return base*power(base,exponent-1)

#11
def count_digits(n):
    if n<10:
        return 1
    return 1+count_digits(n//10)

#12
def reverse_text(text):
    if len(text)<=1:
        return text
    return text[-1]+reverse_text(text[:-1])

#13
def fibonacci(n):
    if n<=1:
        return n
    return fibonacci(n-1)+fibonacci(n-2)

#14
def max_digit(n):
    if n<10:
        return n
    last=n%10
    remaining=max_digit(n//10)
    if last>remaining:
        return last
    return remaining

#15
def mystery(n):
    if n<=1:
        return n
    return mystery(n-1)+mystery(n-2)

#16
def factorial(n):
    if n==0:
        return 1
    return n*factorial(n-1)

#17
def stop_at_zero(n):
    if n==0:
        return
    print(n)
    stop_at_zero(n-1)

    def lab3(n):
        if n==0:
            return 0
        lab3(n-1)
        print(n)

        