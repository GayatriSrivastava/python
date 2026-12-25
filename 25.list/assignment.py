#ques1
n=int(input())
lst=list(map(int,input().split()))
print("First:",lst[0])
print("Last:",lst[-1])

#ques2
n=int(input())
lst=input().split()
pos=int(input())
print(lst[pos])

#ques3
n=int(input())
lst=input().split()
print(lst[-2])

#ques4
n=int(input())
lst=list(map(int,input().split()))
pos=int(input())
new=int(input())
lst[pos]=new
print(lst)

#ques5
n=int(input())
lst=list(map(int,input().split()))
print(lst[:3])

#ques6
n=int(input())
lst=input().split()
print(lst[2:])

#ques7
n=int(input())
lst=list(map(int,input().split()))
print(lst[::2])

#ques8
n=int(input())
lst=input().split()
print(lst[::-1])

#ques9
n=int(input())
lst=list(map(int,input().split()))
num=int(input())
lst.append(num)
print(lst)

#ques10
n=int(input())
lst1=list(map(int,input().split()))
m=int(input())
lst2=list(map(int,input().split()))
lst1.extend(lst2)
print(lst1)

#ques11
n=int(input())
lst=list(map(int,input().split()))
target=int(input())
print(lst.count(target))

#ques12
n=int(input())
lst=list(map(int,input().split()))
lst.sort()
print(lst)

#ques13
r,c=map(int,input().split())
matrix=[]
for i in range(r):
    row=list(map(int,input().split()))
    matrix.append(row)
print(matrix[1][0])

#ques14
r,c=map(int,input().split())
matrix=[]
for i in range(r):
    row=list(map(int,input().split()))
    matrix.append(row)
for i in range(r):
    total=0
    for j in range(c):
        total=total+matrix[i][j]
    print(total)

#ques15
r,c=map(int,input().split())
A=[]
B=[]
for i in range(r):
    row=list(map(int,input().split()))
    A.append(row)
for i in range(r):
    row=list(map(int,input().split()))
    B.append(row)
result=[]
for i in range(r):
    row=[]
    for j in range(c):
        row.append(A[i][j]+B[i][j])
    result.append(row)
for i in range(r):
    for j in range(c):
        print(result[i][j],end=" ")
    print()