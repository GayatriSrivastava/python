import json
with open('student.json', 'r', encoding='utf-8') as file:
    student=json.load(file)
print('name:',student['name'])
print("Age:",student['age'])
print("Course:",student['course'])
