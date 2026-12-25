line=input("enter the line you want to check:")
var=input("enter the letter you want to check in that line")
count=0
for i in line:
    if ((i.isalpha() )and i.lower()==var.lower()):
        count=count+1
    if  ((i.isdigit())and i==var):
        count=count+1
    if (not i.isalnum() and i==var):
        count=count+1
    if (var==" "):
        count=count+1
print(count)