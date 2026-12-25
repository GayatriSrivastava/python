
#q1
a = input().split()
s = set(a)
print(s)


#q2
a = input().split()
s = set(a)
n = input()
print(n in s)


#q3
a = input().split()
s = set(map(int, a))
n = int(input())
s.add(n)
print(s)


#q4
a = input().split()
s = set(map(int, a))
n = int(input())
s.remove(n)
print(s)


#q5
a = input().split()
s = set(a)
print(len(s))


#q6
a = set(map(int, input().split()))
b = set(map(int, input().split()))
print(a | b)


#q7
a = set(map(int, input().split()))
b = set(map(int, input().split()))
print(a & b)


#q8
a = set(map(int, input().split()))
b = set(map(int, input().split()))
print(a - b)


#q9
a = set(map(int, input().split()))
b = set(map(int, input().split()))
print(a ^ b)


#q10
a = set(map(int, input().split()))
b = set(map(int, input().split()))

for i in b:
    a.discard(i)

print(a)


#q11
a = set(input().split())
b = set(input().split())
print(len(a & b))


#q12
a = set(map(int, input().split()))
b = set(map(int, input().split()))

print(a - b)
print(b - a)


#q13
a = set(input().split())
b = set(input().split())
print(len(a | b))


#q14
a = set(input().split())
b = set(input().split())
print(a - b)


#q15
a = set(map(int, input().split()))
b = set(map(int, input().split()))
c = set(map(int, input().split()))

s = (a & b) | (b & c) | (a & c)
s = s - (a & b & c)

print(s)
