line=input("enter a line that you want to check:")
digit=0
spaces=0
for i in line:
    if i==" ":
        spaces=spaces+1
    elif(i.isdigit()):
        digit=digit+1
    else:
        pass
print("digits=",digit)
print("spaces=",spaces)