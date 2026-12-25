import csv
with open('stud.csv','r',newline='') as file:
    reader=csv.DictReader(file)
    with open('passed.csv','w',newline='') as file2:
        writer=csv.DictWriter(file2,fieldnames=['name','marks'])
        writer.writeheader()
        for row in reader:
            if int(row['marks'])>=40:
                writer.writerow(row)
