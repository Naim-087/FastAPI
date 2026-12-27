#Imports the FastAPI class from the fastapi library.

from fastapi import FastAPI

# app = FastAPI()
# What it does: Creates an instance (an actual working object) of the FastAPI class and names it app.
# The concept: This app object is the central hub of your entire API. When you run your server (using a tool like uvicorn), 
# the server points directly to this app object to hand off incoming HTTP requests

app = FastAPI()

# @app.get("/")
# What it does: A Python decorator (FastAPI calls this a path operation decorator). 
# It attaches the function below it to a specific HTTP route.
# The concept: This directly maps to your HTTP theory:
# .get specifies the HTTP Method (GET, used for reading/retrieving data). 
# You could also use .post, .put, .patch, or .delete.
# "/" specifies the URL Path (the root endpoint, e.g., [http://127.0.0.1:8000/](http://127.0.0.1:8000/)).
# Combined, it tells FastAPI: "Whenever a client sends an HTTP GET request to /, execute the function directly underneath this line."


@app.get("/") #Fast api uses decorator / routes

def home():
    return { " message " : "Welcome to Task Management API "}


# 4. def home():
# What it does: Defines a standard Python function (FastAPI calls this a path operation function).
# The concept: This is your request handler. Whenever the route above is triggered, FastAPI runs this function. The function name (home) doesn't affect the URL—it's just for you and the auto-generated documentation. 
# (Note: You can also write async def home(): when you start doing non-blocking work like database calls).


# 5. return {"message": "Welcome to Task Management API"}

# What it does: Returns a standard Python dictionary (dict).
# The concept: FastAPI handles the HTTP response heavy lifting for you automatically:
# Serialization: Converts the Python dict into a valid JSON response body.
# Response Headers: Automatically attaches Content-Type: application/json and Content-Length headers.
# Status Code: Automatically sets the HTTP status code to 200 OK.





#Implement POST endpoint



from fastapi import status, HTTPException
from app.schemas import TaskCreator, TaskResponse, TaskUpdate



#Temporary  database
tasks = [
    {
        "id": 1,
        "title": "Learn Python",
        "description": "Practice Python basics",
        "completed": False
    },
    {
        "id": 2,
        "title": "Learn FastAPI",
        "description": "Understand FastAPI",
        "completed": False
    },
    {
        "id": 3,
        "title": "Build API",
        "description": "Create a REST API",
        "completed": True
    },
    {
        "id": 4,
        "title": "Learn SQL",
        "description": "Practice SQL queries",
        "completed": False
    },
    {
        "id": 5,
        "title": "Test API",
        "description": "Test API endpoints",
        "completed": True
    }
]


#POST -Create  a new task

@app.post("/tasks", response_model=TaskResponse, status_code=status.HTTP_201_CREATED)

# "@app.post(""/tasks"")"	Defines a POST endpoint
# response_model=TaskResponse	Defines the response structure
# status_code=201	Returns HTTP 201 Created


def create_task(task : TaskCreator):
    new_id = len(tasks) + 1                 # Generate a new task ID

    new_task = {                            # create the tasks
        "id": new_id,
        "title": task.title,
        "description": task.description,
        "completed": task.completed
    }

    tasks.append(new_task)                  # Store the task
    return new_task




#Implement GET endpoints

#Get - retrive all tasks

@app.get("/tasks", response_model=list[TaskResponse])
def get_all_task():
    return tasks


# Retriving a single task

@app.get("/tasks/{task_id}", response_model= TaskResponse)
def get_task(task_id : int):

    for task in tasks:
        if task["id"] == task_id : 
            return task

    raise HTTPException( status_code = 404 , detail = 'Task not found')









#Implement PUT endpoints
# PUT - Update an existing task

@app.put("/tasks/{task_id}", response_model=TaskResponse)
def update_task(task_id: int, updated_task: TaskUpdate):

    for task in tasks:

        if task["id"] == task_id:

            task["title"] = updated_task.title
            task["description"] = updated_task.description
            task["completed"] = updated_task.completed

            return task

    raise HTTPException(
        status_code=404,
        detail="Task not found"
    )


