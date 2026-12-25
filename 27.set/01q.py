fruits = {"apple", "pear"}
fruits.update(["orange", "pear","lemon"])
print(fruits)

numbers = {10, 20, 30}
numbers.remove(20)
numbers.discard(99)  
numbers.add(40)
numbers.pop()
numbers.discard(10)
numbers.update([50, 60, 70])
print(numbers)       

A={1,2,3}
B={3,4,5}
print(A|B)
print(A&B)
print(A.intersection(B))

print()