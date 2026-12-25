def show(n):
    if n==0:
        print("end")
        return
    print("start",n)
    show(n-1)
    print("back",n)
print(show(2))