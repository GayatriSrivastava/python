import json
profile = {"name": "Ravi", "skills": ["Python", "Git"], "active": True}
with open('profile.json','w',newline='')as file:
    json.dump(profile,file, indent=4)
   