import csv
with open('employees.csv','a+',newline='') as file:
    file.seek(0)
    content=file.read()
    file.write('')
    writer=csv.writer(file)
    writer.writerow([103,"Amit"])