# Q1. Student Details
# Create a dictionary with a student's name, roll_no, course and city. Print all keys using keys() and all values using values().


# info={
#     "name":"Ankit",
#     "roll":21,
#     "course":"CSE",
#     "city":"Lucknow"
# }
# print(info.keys())
# print(info.values())


# Q2. Key-Value Pairs
# Create a dictionary of five countries and their capitals. Use items() and a loop to print each pair as The capital of India is New Delhi.

# d={"India":"New Delhi","USA":"Washington DC","France":"Paris","Japan":"Tokyo","Italy":"Rome"}


# for key,value in d.items():
#     print(f"{value} is the capital of {key}.")


# Q3. Safe Access
# Given book = {"title": "Python Basics", "author": "R. Sharma", "price": 450}, use get() to print the title, the price and the publisher. If the publisher is missing, print Not Available.

# book = {"title": "Python Basics", "author": "R. Sharma", "price": 450}

# title=book.get("title")
# price=book.get("price")
# publisher=book.get("author","Not available")

# print(title, price, publisher)


# Q4. Clearing a Cart
# Create a shopping cart dictionary with four items and their quantities. Print it, empty it using clear(), and print it again.


# cart={"apple":12,"bread":1,"notebook":4,"jam":1}

# print(cart)
# cart.clear()
# print(cart)


# Q5. Total Marks
# Store the marks of five subjects in a dictionary. Using values(), find the total, average, highest and lowest marks.


# total=0
# result={"Maths":90,"C":"100","Python":95,"DOMS":78,"JS":80}
# marks=result.values()
# high=0
# low=0
# for i in marks:
#     if(int(i)>high):
#         high=int(i)
#     else:
#         low=int(i)

#     total+=int(i)
# avg=total/5
# print("The total marks are: ",total)
# print("The average marks are: ",avg)
# print("The highest marks are: ",high)
# print("The lowest marks are: ",low)


# Q6. Search a Product
# Create a dictionary of products and prices. Accept a product name from the user and print its price using get(). Show Product not found if it is not available.


# cart={"apple":60,"bread":30,"notebook":100,"jam":300}

# product=input("Enter the product you want to search: ")
# search=cart.get(product,"Not available")
# print("Price is ",search)



# Q7. Check Key and Value
# Given fruits = {"Apple": 120, "Banana": 50, "Mango": 90}, accept a fruit name and check it using keys(). Then accept a price and check it using values().


# fruits = {"Apple": 120, "Banana": 50, "Mango": 90}

# new=input("Enter the name of the fruit: ")
# price=int(input("Enter the new price"))
# fruits[new]=price
# print(fruits.keys())
# print(fruits.values())


# Q8. Employee Salaries
# Create a dictionary of five employees and their salaries. Use items() to print employees earning more than ₹40,000, and count them.

# count=0
# employees={"Rahul":80000,"Neha":60000,"David":90000,"Asha":40000,"Suraj":10000}
# for name,salary in employees.items():
#     if(int(salary)>40000):
#         print(name,salary)
#         count+=1
# print(count)

# Q9. Even and Odd Values
# Given numbers = {"a": 11, "b": 24, "c": 37, "d": 48, "e": 50}, use items() to print the keys with even values and the keys with odd values separately.

# numbers = {"a": 11, "b": 24, "c": 37, "d": 48, "e": 50}

# odd=[]
# even=[]

# for i,j in numbers.items():
#     if(int(j)%2==0):
#         even.append(i)
#     else:
#         odd.append(i)
# print(even)
# print(odd)


# Q10. Total Revenue Using Two Dictionaries
# Given:

# price = {"Pen": 10, "Notebook": 50, "Bag": 700, "Bottle": 250}
# quantity_sold = {"Pen": 120, "Notebook": 45, "Bag": 8, "Bottle": 20}
# Calculate the revenue of each product and the total revenue of all products.


# price = {"Pen": 10, "Notebook": 50, "Bag": 700, "Bottle": 250}
# quantity_sold = {"Pen": 120, "Notebook": 45, "Bag": 8, "Bottle": 20}

# total=0
# for key in price.keys():
#     rev=int(price[key])*int(quantity_sold[key])
#     print("revenue: ",rev)
#     total+=rev
# print("Total revenue is: ",total)


# Q11. Student Report
# Given:

# students = {
#     "Aisha": {"Maths": 85, "Science": 96, "English": 78},
#     "Rahul": {"Maths": 62, "Science": 58, "English": 70},
#     "Meena": {"Maths": 95, "Science": 92, "English": 98}
# }
# Use items() and values() to print each student's subject marks, total and percentage (each subject is out of 100).


# students = {
#     "Aisha": {"Maths": 85, "Science": 96, "English": 78},
#     "Rahul": {"Maths": 62, "Science": 58, "English": 70},
#     "Meena": {"Maths": 95, "Science": 92, "English": 98}
# }

# for key,value in students.items():
#     total=0
#     for marks in value.values():
#         print("Marks",marks)
#         total+=int(marks)
#     percent=total/5
#     print("Total is ",total)
#     print("percentage is ",percent)
#     print()


# Q12. Class Topper
# Using the students dictionary from Q11, find the student with the highest total marks.


# students = {
#     "Aisha": {"Maths": 85, "Science": 96, "English": 78},
#     "Rahul": {"Maths": 62, "Science": 58, "English": 70},
#     "Meena": {"Maths": 95, "Science": 92, "English": 98}
# }

# high=0
# name=""
# for key,value in students.items():
#     a=value.values()
#     if(high<max(a)):
#         high=max(a)
#         name=key
# print("The student with the highest marks is: ",name)
# print("The highest marks are: ",high)


# Q13. Low Stock Alert
# Create a dictionary of products and their stock quantities. Use items() to print the products with stock below 10. Then find the total stock using values().


# cart= {"Pen": 120, "Notebook": 45, "Bag": 8, "Bottle": 20}

# total=0
# for key,value in cart.items():
#     if int(value)<10:
#         print(key)
#     total+=int(value)
# print("The total is :",total)


# Q14. Phone Book
# Write a menu-driven program with these options: search a contact using get(), show all names using keys(), show all contacts using items(), delete all contacts using clear() and exit.


# phonebook = {
#     "Gayatri": "9876543210",
#     "Govind": "9876543211",
#     "Rashi": "9876543212",
#     "Krish": "9876543213",
#     "Keshav": "9876543214"
# }

# print("""Your choices are:

# 1.search a contact
# 2.show names
# 3.show contacts
# 4.delete all contacts""")

# choice=int(input("Enter a choice: "))

# match(choice):
#     case 1:
#         search=input("Enter the name: ")
#         print(phonebook.get(search))
#     case 2:
#         for i in phonebook.keys():
#             print(i)
#     case 3:
#         for i,j in phonebook.items():
#             print(i,j,sep=":")
#     case 4:
#         phonebook.clear()
#         print(phonebook)
    

# Q15. Restaurant Bill
# Create a menu dictionary of dishes and prices, and an empty order dictionary. Display the menu using items(). Accept dishes and quantities from the user, check each price with get(), print the bill with the grand total and then empty the order using clear().

# menu={
#     "Pizza": 250,
#     "Burger": 120,
#     "Pasta": 180,
#     "Sandwich": 100,
#     "French Fries": 90,
#     "Momos": 150
# }

# for i,j in menu.items():
#     print(i,j,sep="-")

# order={}
# dish=input("Enter the dish you want to eat: ")
# qty=int(input("Enter the quantity: "))

# order["Dish"]=dish
# order["Qty"]=qty

# bill={}

# bill["Dish"]=order["Dish"]
# bill["Price"]=int(menu[dish])*int(order["Qty"])

# print(bill)
# order.clear()