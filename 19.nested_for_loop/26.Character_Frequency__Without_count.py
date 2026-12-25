str=input("enter a string: ")
x=0
for ch in str:
    count=0
    y=0
    for j in str:
        if(ch==j):
            if (y<x):
                break
            else:
                count+=1
        y+=1
    x+=1
    if count>0:
        print(ch,count)