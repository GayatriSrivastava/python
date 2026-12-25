# # student = {'Sales': ['Asha', 'Ravi'], 'Tech': ['Mina', 'Ravi']}
# # dictionary = {}
# # for dept, names in student.items():
# #     for name in names:
# #         if name not in dictionary:
# #             dictionary[name] = []
# #         dictionary[name].append(dept)
# # for name in sorted(dictionary):
# #     print(name + ": " + ", ".join(dictionary[name]))

# # using list append
# departments = {
#     'Sales': ['Asha', 'Ravi'],
#     'Tech': ['Mina', 'Ravi']
# }

# employees = {}

# for dept in departments:
#     for employee in departments[dept]:
#         if employee not in employees:
#             employees[employee] = dept
#         else:
#             employees[employee] = employees[employee] + ", " + dept

# for employee in sorted(employees):
#     print(employee + ": " + employees[employee])


# # using string concatanation 
# departments = {
#     'Sales': ['Asha', 'Ravi'],
#     'Tech': ['Mina', 'Ravi']
# }

# employees = {}

# for dept in departments:
#     for employee in departments[dept]:
#         if employee not in employees:
#             employees[employee] = []
#         employees[employee].append(dept)

# for employee in sorted(employees):
#     print(employee + ": " + ", ".join(employees[employee]))


#     x={}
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

# for i in l:
#     if type(x[i])==listj8:
#         print(i,",".join(x[i]),sep=":")
#     else:
#         print(i,x[i],sep=":")