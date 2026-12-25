with open("students.txt", "r", encoding="utf-8") as file:
    print(file.read())
    print(file.closed)
print(file.closed)