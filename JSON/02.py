import json
student = {'name': 'Neha', 'marks': 90, 'passed': True}
with open('result.json', 'w', encoding='utf-8') as file:
    json.dump(student, file, indent=4, ensure_ascii=False)