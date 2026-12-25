import csv
with open("ques.csv","r",encoding="utf-8", newline="") as file:
    reader=csv.DictReader(file)
    total=0
    for row in reader:
        marks = int(row['marks'])
        total += marks
        count += 1
        if marks >= 80:
            print(row['name'])
print('Total:', total)
if count > 0:
    print('Average:', total / count)
else:
    print('No student records')