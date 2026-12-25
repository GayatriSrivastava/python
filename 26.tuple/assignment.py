#ques1
t=(4,7,9)
print(t)

#ques2
t=("red","blue","green","yellow")
print(t[0])
print(t[-1])

#ques3
t=(12,5,8,20,3)
print(len(t))

#ques4
t=("apple","mango","pear")
fruit="mango"
print(fruit in t)

#ques5
t=(2,4,6,8,10,12)
print(t[1:4])

#ques6
t1=(1,3,5)
t2=(2,4)
t3=t1+t2
print(t3)

#ques7
t=("ha","ho")
n=3
print(t*n)

#ques8
t=(5,2,5,7,5,9)
num=5
print(t.count(num))

#ques9
t=(14,3,9,6)
print(min(t))
print(max(t))
print(sum(t))

#ques10
t=("Mina",21,"Pune")
name,age,city=t
print(name)
print(age)
print(city)

#ques11
t=(3,6,9,12,15)
print(t[::-1])

#ques12
t=(10,20,30,40,50)
first,*middle,last=t
print(first)
print(middle)
print(last)

#ques13
t=(8,4,6,4,2)
num=4
print(t.index(num))

#ques14
t=(5,10,15,20)
new=t+(25,)
print(new)

#ques15
a=7
b=12
a,b=b,a
print(a)
print(b)