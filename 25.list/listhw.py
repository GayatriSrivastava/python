#q1 
# l=[1,2,3,4,5]
# print(l[0],l[-1])


#q2
# l=["Nirmal","Krish","Govind","Abhijit","Aman"]
# l[1]="keshav"
# print(l)

#q3
# l=[1,2,3,4,5]
# for i in l:
#     print(i)


#q4
# l=[1,2,3,4]
# l.append([5,6])
# l.insert(0,-1)
# l.extend([7,8,9])
# print(l)


#q5
# l=[1,2,3,4,5]
# l.remove(3)
# print(l.pop(2))
# print(l)

#q6
# l=[1,2,3,4,5]
# print(0 in l)


#q7
# l=[1,2,3,4,5]
# print(len(l))


#q8
# l=[1,2,3,4,5,6,7,8,9,10]
# print(l[0:5])



#q9
# l=[1,2,3,4,5]
# print(l[::2])


#q10
# l=[1,2,3,4,5]
# new=l[::-1]
# print(l)
# print(new)



#q11
# l=[[1,2,3],[4,5,6],[7,8,9]]
# print(l[0])


#q12
# l=[[1,2,3],
#    [4,5,6],
#    [7,8,9]]
# for i in l:
#     for j in i:
#         print(j,end="")
#     print()


#q13
# m=[[1,2],
#    [3,4]]
# sum=0
# for i in m:
#     for j in i:
#         sum+=j
# print(sum)

#q14
m1=[[1,2],
    [3,4]]
m2=[[5,6],
    [7,8]]
result=[[0,0],
        [0,0]]
for i in range(len(m1)):
    for j in range(len(m1[i])):
        result[i][j]=m1[i][j]+m2[i][j]
print(result)