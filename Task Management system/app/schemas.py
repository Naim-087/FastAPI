from pydantic import BaseModel


#Schema for creating a task

class TaskCreator(BaseModel):
    title : str
    description : str
    completed : bool = False #client does not have complete it


#Schema for returning a task

class TaskResponse(BaseModel):
    id : int
    title : str
    description : str
    completed : bool


#Schema for updating an existing task

class TaskUpdate(BaseModel):
    title : str
    description : str
    completed : bool
    