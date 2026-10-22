#factorial without loops using recursion
n = int(input("enter the factorial you want to calculate"))
def rec(n):
    if(n==0)or(n == 1):
        return 1
    return n*rec(n - 1)
print(rec(n))