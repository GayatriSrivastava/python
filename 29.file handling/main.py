subjects=[]
marks=[]
for i in range(6):
    name=input("Enter subject name: ")
    m=int(input("Enter subject marks: "))
    subjects.append(name)
    marks.append(m)
with open("marks.txt","w") as file:
    for i in range(6):
        file.write(subjects[i]+": "+str(marks[i])+"\n")
with open("marks.txt","r") as file:
    data=file.readlines()
total=0
for m in marks:
    total+=m
print("Total marks:",total)
smallest=marks[0]
for m in marks:
    if m<smallest:
        smallest=m
best_of_5=total-smallest
print("Best of 5:",best_of_5)
percentage=(best_of_5/500)*100
print("Percentage:",percentage)
with open("marks.txt","a") as file:
    file.write("\nTotal marks: "+str(total))
    file.write("\nBest of 5: "+str(best_of_5))
    file.write("\nPercentage: "+str(percentage)+"%")