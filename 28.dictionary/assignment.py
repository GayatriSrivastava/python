# Problem 1 — Easy
# Problem Statement: Create a dictionary from the given name and age, then print the dictionary. Input:

# name: Asha
# age: 19
# Output:

# {'name': 'Asha', 'age': 19}

# print(dict(name="Asha",age=19))

# Problem 2 — Easy
# Problem Statement: Given a dictionary and a key, print the value for that key. Input:

# {'name': 'Ravi', 'city': 'Pune'}
# city
# Output:

# Pune


# d={'name':'Ravi','city':'Pune'}
# print(d['city'])




# Problem 3 — Easy
# Problem Statement: Given a dictionary of a product and its price, update the price and print the dictionary. Input:

# {'item': 'pen', 'price': 10}
# price = 15
# Output:

# {'item': 'pen', 'price': 15}


# d={'item':'pen','price':10}
# d.update({'price':15})
# print(d)



# Problem 4 — Easy
# Problem Statement: Given a dictionary and a new key-value pair, add the pair and print the dictionary. Input:

# {'name': 'Mina'}
# course: Python
# Output:

# {'name': 'Mina', 'course': 'Python'}

# info={'name':'Mina'}
# info['course']='Python'
# print(info)



# Problem 5 — Easy
# Problem Statement: Given a dictionary and a key, remove that key and its value. Print the updated dictionary. The key is guaranteed to exist. Input:

# {'red': '#f00', 'green': '#0f0', 'blue': '#00f'}
# green
# Output:

# {'red': '#f00', 'blue': '#00f'}


# color={'red': '#f00', 'green': '#0f0', 'blue': '#00f'}
# del color['green']

# print(color)


# Problem 6 — Moderate
# Problem Statement: Given a dictionary of subject marks, print each subject and mark on a separate line in the input order. Input:

# {'Math': 90, 'Science': 85, 'English': 88}
# Output:

# Math 90
# Science 85
# English 88

# sub={'Math': 90, 'Science': 85, 'English': 88}
# for key,value in sub.items():
#     print(key,value)

# Problem 7 — Moderate
# Problem Statement: Given a dictionary and a key that may be missing, print its value. If the key is missing, print Unknown. Input:

# {'name': 'Arun', 'age': 20}
# city
# Output:

# Unknown

# info={'name':'Arjun','age':20}

# print(info.get('city',"unknown"))



# Problem 8 — Moderate
# Problem Statement: Given a dictionary of item names and prices, print the total price of all items. Input:

# {'book': 120, 'pen': 15, 'bag': 500}
# Output:

# 635
# item={'book': 120, 'pen': 15, 'bag': 500}
# sum=0
# for value in item.values():
#     sum+=value
# print(sum)


# Problem 9 — Moderate
# Problem Statement: Given two dictionaries, combine them and print the result. If a key appears in both, use the value from the second dictionary. Input:

# {'a': 1, 'b': 2}
# {'b': 5, 'c': 3}
# Output:

# {'a': 1, 'b': 5, 'c': 3}


# one={'a': 1, 'b': 2}
# two={'b': 5, 'c': 3}

# one.update(two)
# print(one)

# Problem 10 — Moderate
# Problem Statement: Given a list of words, count how many times each word appears. Print the word-count dictionary. Input:

# apple pear apple mango pear apple
# Output:

# {'apple': 3, 'pear': 2, 'mango': 1}


# l=['apple','apple','pear','mango','pear','apple']

# d={}
# for i in l:
#     d[i]=l.count(i)
# print(d)

# Problem 11 — Hard
# Problem Statement: Given a dictionary of students and their marks, print the name and marks of the student with the highest marks. The highest score is unique. Input:

# {'Asha': 82, 'Ravi': 95, 'Mina': 88}
# Output:

# Ravi 95
# dit={'Asha': 82, 'Ravi': 95, 'Mina': 88}
# print(max(dit, key=dit.get),max(dit.values()))


# Problem 12 — Hard
# Problem Statement: Given a dictionary of students with nested dictionaries of subject marks, print the named student's mark in the requested subject. Input:

# {'Asha': {'Math': 90, 'Science': 85}, 'Ravi': {'Math': 78, 'Science': 92}}
# Ravi
# Science
# Output:
# 92

# d={'Asha': {'Math': 90, 'Science': 85}, 'Ravi': {'Math': 78, 'Science': 92}}
# print(d['Ravi']['Science'])


# Problem 13 — Hard
# Problem Statement: Given a dictionary mapping names to unique ID numbers, create and print a new dictionary mapping each ID number to its name. Input:

# {'Asha': 101, 'Ravi': 102, 'Mina': 103}
# Output:

# {101: 'Asha', 102: 'Ravi', 103: 'Mina'}

# x={}
# d={'Asha': 101, 'Ravi': 102, 'Mina': 103}
# for key,value in d.items():
#     x[value]=key
    
# print(x)


# Problem 14 — Hard
# Problem Statement: Given a dictionary of products and prices, print the names of all products whose price is at least the given minimum. Print the names in alphabetical order, one per line. Input:

# {'tea': 40, 'coffee': 80, 'juice': 60, 'water': 20}
# 60
# Output:

# coffee
# juice

# x=[]
# d={'tea': 40, 'coffee': 80, 'juice': 60, 'water': 20}
# for key,value in d.items():
#     if value>=60:
#         x.append(key)
# x.sort()
# for i in x:
#     print(i)


# Problem 15 — Hard
# Problem Statement: Given a dictionary of departments and employee lists, print each employee with their department. Print one employee: department pair per line, sorting lines alphabetically by employee name. Input:

# {'Sales': ['Asha', 'Ravi'], 'Tech': ['Mina', 'Ravi']}
# Output:

# Asha: Sales
# Mina: Tech
# Ravi: Sales, Tech


# x={}
# d={'Sales': ['Asha', 'Ravi'], 'Tech': ['Mina', 'Ravi']}
# for key,value in d.items():
#     for i in value:
#         if i in x:
#             x[i]=[x[i],key]
#         else:
#             x[i]=key
        

# l=[]
# l.extend(x.keys())
# l.sort()

# i=0
# for key,value in x.items():
#     if type(x[l[i]])==list:
#         print(l[i],", ".join(x[(l[i])]),sep=": ")
#     else:
#         print(l[i],x[(l[i])],sep=": ")
#     i+=1