import json

user = {
    "name":"Naim",
    "age":25,
    "skills":['python','Fastapi','SQL'],
    "is_active":True
}

json_data = json.dumps(user,indent=4)

print(json_data)
print(type(json_data))