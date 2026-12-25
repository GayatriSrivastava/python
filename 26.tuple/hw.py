#ques1
t=(10,20,30,40,50)
print(t)

#ques2
t=("Gayatri",18,"Surat")
print(t[0])
print(t[1])
print(t[2])

#ques3
t=("apple","banana","mango","orange","grapes","kiwi")
print(t[0])
print(t[2])
print(t[-1])

#ques4
t=(1,2,3,4,5,6,7,8,9,10)
print(t[2:7])

#ques5
t=(1,2,3,4,5)
print(t[::-1])

#ques6
t1=(1,2,3)
t2=(4,5,6)
t3=t1+t2
print(t3)

#ques7
t=(1,2,3)
print(t*3)

#ques8
t=(10,20,30,40,50,60)
print(50 in t)

#ques9
t=(10,20,10,30,10,40)
print(t.count(10))

#ques10
t=(12,5,8,20,15)
print(min(t))
print(max(t))
print(sum(t))

#ques11
t=(10,20,30,40,50)
for i in t:
    print(i)

#ques12
t=(10,)
print(type(t))

#ques13
t=(10,20,30,40)
t[1]=50
print(t)

#ques14
t=("Rahul",18,95)
name,age,marks=t
print(name)
print(age)
print(marks)

#ques15
a=10
b=20
a,b=b,a
print(a)
print(b)