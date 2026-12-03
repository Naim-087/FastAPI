import json

user = {
    "name": "Naim",
    "age": 25,
    "skills": ["Python", "FastAPI"]
}

with open("user.json", "w") as file:
    json.dump(user, file, indent=4)

print("JSON file created successfully!")