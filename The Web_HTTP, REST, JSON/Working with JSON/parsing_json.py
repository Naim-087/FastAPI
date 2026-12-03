json_data = '''
{
    "name": "Naim",
    "age": 25,
    "skills": ["Python", "FastAPI"],
    "is_active": true
}
'''

import json
user = json.loads(json_data)

print(user)
print(type(user))

print(user["name"])
print(user["age"])
print(user["skills"])
