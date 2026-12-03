# Working with JSON

## Overview

JSON (JavaScript Object Notation) is a lightweight, text-based data format used to exchange information between clients and servers.

It is widely used in REST APIs, web applications, configuration files, and AI/ML systems.

JSON is language-independent and commonly used with Python for API communication and data processing.

## 1. JSON Data Types

JSON supports six main data types:

| Data Type | Example |
|---|---|
| String | `"name": "Naim"` |
| Number | `"age": 25` |
| Boolean | `"active": true` |
| Null | `"address": null` |
| Array | `"skills": ["Python", "SQL"]` |
| Object | `"user": {"name": "Naim"}` |

**Example JSON:**

```json
{
    "name": "Naim",
    "age": 25,
    "active": true,
    "skills": ["Python", "FastAPI"],
    "address": null
}
```

## 2. JSON and Python Data Types

Python uses different data types to represent JSON values.

| JSON | Python |
|---|---|
| Object | Dictionary (`dict`) |
| Array | List (`list`) |
| String | String (`str`) |
| Number | Integer / Float (`int` / `float`) |
| Boolean | Boolean (`bool`) |
| Null | None (`None`) |

Understanding this mapping is essential when working with JSON in Python.

## 3. Producing JSON in Python

Python provides the built-in `json` module to convert Python objects into JSON.

### `json.dumps()`

Converts a Python object into a JSON-formatted string.

```python
import json

user = {
    "name": "Naim",
    "age": 25,
    "skills": ["Python", "FastAPI"]
}

json_data = json.dumps(user, indent=4)

print(json_data)
```

### `json.dump()`

Writes Python data directly into a JSON file.

```python
import json

user = {
    "name": "Naim",
    "age": 25
}

with open("user.json", "w") as file:
    json.dump(user, file, indent=4)
```

## 4. Parsing JSON in Python

Parsing means converting JSON data into Python objects so that it can be accessed and manipulated.

### `json.loads()`

Converts a JSON string into a Python object.

```python
import json

json_data = '{"name": "Naim", "age": 25}'

user = json.loads(json_data)

print(user["name"])
print(user["age"])
```

### `json.load()`

Reads JSON data directly from a file and converts it into Python objects.

```python
import json

with open("user.json", "r") as file:
    user = json.load(file)

print(user)
```

## 5. Manipulating JSON Data

After parsing JSON, you can manipulate it using standard Python operations.

```python
import json

json_data = '''
{
    "name": "Naim",
    "age": 25,
    "skills": ["Python", "SQL"]
}
'''

user = json.loads(json_data)

# Access data
print(user["name"])

# Update data
user["age"] = 26

# Add new data
user["email"] = "naim@example.com"

# Add an item to an array
user["skills"].append("FastAPI")

# Remove data
del user["email"]

# Convert back to JSON
updated_json = json.dumps(user, indent=4)

print(updated_json)
```

## 6. JSON Validation and Error Handling

JSON must follow valid syntax rules. Invalid JSON cannot be parsed successfully.

Common JSON errors include:

- Missing commas.
- Using single quotes instead of double quotes.
- Missing quotation marks around object keys.
- Trailing commas.
- Invalid data types or malformed structures.

**Example:**

```python
import json

invalid_json = '{"name": "Naim", "age": 25,}'

try:
    data = json.loads(invalid_json)
    print(data)

except json.JSONDecodeError as error:
    print(f"Invalid JSON: {error}")
```

### Structural Validation with Pydantic

Valid JSON syntax does not guarantee that the data has the correct structure or values.

Pydantic validates data against defined schemas.

```python
from pydantic import BaseModel, EmailStr

class User(BaseModel):
    name: str
    age: int
    email: EmailStr

data = {
    "name": "Naim",
    "age": 25,
    "email": "naim@example.com"
}

user = User.model_validate(data)

print(user.name)
```

This helps ensure that incoming API data follows the expected structure and types.

## 7. JSON in REST APIs

JSON is the most common data exchange format in REST APIs.

**Example HTTP request:**

```http
POST /api/users
Content-Type: application/json

{
    "name": "Naim",
    "age": 25
}
```

**FastAPI example:**

```python
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class User(BaseModel):
    name: str
    age: int

@app.post("/users")
def create_user(user: User):
    return {
        "message": "User created successfully",
        "user": user
    }
```

FastAPI automatically parses the JSON request body, validates it using Pydantic, and serializes the response into JSON.

## 8. Important JSON Functions

| Function | Purpose |
|---|---|
| `json.dumps()` | Python object → JSON string |
| `json.dump()` | Python object → JSON file |
| `json.loads()` | JSON string → Python object |
| `json.load()` | JSON file → Python object |

**Important:** `dump` and `dumps` produce JSON, while `load` and `loads` parse JSON.

## 9. Practical Exercises

- Create Python dictionaries and convert them into JSON strings.
- Write Python objects into JSON files.
- Read and parse JSON files.
- Access, update, add, and delete JSON properties.
- Handle invalid JSON using exception handling.
- Validate JSON data using Pydantic models.
- Build a FastAPI endpoint that accepts and returns JSON.
- Use Python `requests` to send JSON data to a REST API.

## Learning Objectives

By completing this module, you should be able to:

- Understand JSON syntax and data types.
- Produce and parse JSON using Python.
- Read and write JSON files.
- Manipulate nested JSON structures.
- Handle JSON parsing errors.
- Validate JSON data using Pydantic.
- Exchange JSON data through REST APIs.
