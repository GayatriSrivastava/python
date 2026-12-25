import csv
total=0
count=0
with open('marks.csv','r',newline='') as file:
    reader=csv.DictReader(file)
    for row in reader:
        total+=int(row['marks'])
        count+=1
if count==0:
    print("No records found")
else:
    average=total/count
    print("Total:",total)
    print(f"Average: {average:.2f}")

