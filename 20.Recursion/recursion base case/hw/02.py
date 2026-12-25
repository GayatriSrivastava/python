def total(n):
    if n == 0:
        return 0

    return n + total(n - 1)
total(2)
print(total(2))