line=input("enter a line:")
count=0
for i in line: 
    if ((i>="a"and i<="z")or(i>="A"and i<="Z")):
        count=count+1
        # print(i)
    else:
        pass
print(count)