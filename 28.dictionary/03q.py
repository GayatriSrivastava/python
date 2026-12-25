dict = {}
count = 0
fruit = input("Enter fruit name: ")
dict[fruit] = count
for i in dict:
        if dict[i] == fruit:
            count += 1
        dict[fruit] = count
        break_input=("do u want to continue:")
        if break_input.lower()=="no":
             break
print(dict)