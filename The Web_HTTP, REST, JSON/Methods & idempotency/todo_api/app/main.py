# We'll connect all the components we've built:
# - database.py → Database connection and sessions.
# - models.py → Database table structure.
# - schemas.py → Request validation and response serialization.
# - main.py → REST API endpoints and business logic.


from fastapi import (
    FastAPI,Depends,
    HTTPException,
    Query,
    Response,
    status
)

from sqlalchemy.orm import Session
from sqlalchemy import select

from .database import Base, engine, get_db
from .models import Task
from .schemas import (
    TaskCreate,
    TaskReplace,
    TaskPatch,
    TaskRead
)

# ==========================================
# DATABASE INITIALIZATION
# ==========================================

Base.metadata.create_all(bind=engine)

# ==========================================
# FASTAPI APPLICATION
# ==========================================

app = FastAPI (
    title="Todo Task Management API",
    description= "REST API for managing tasks and practicing HTTP methods",
    version="1.0.0"
)


# ==========================================
# 1. CREATE TASK (POST)
# ==========================================


@app.post(
    "/tasks",
    response_model=TaskRead,
    status_code=status.HTTP_201_CREATED,
    tags=["Tasks"]
)

def created_task(payload : TaskCreate, db:Session = Depends(get_db)):

    new_task = Task(**payload.model_dump())
    db.add(new_task)
    db.commit()
    db.refresh(new_task)
    return new_task

# ==========================================
# 2. GET ALL TASKS (GET)
# =========================================

@app.get(
    "/tasks",
    response_model=list[TaskRead],
    tags=["Tasks"]
)

def get_all_tasks(
    completed: bool | None = Query(default=None),
    priority: str | None = Query(
        default=None,
        pattern="^(low|medium|high)$"
    ),
    search: str | None = Query(default=None, min_length=1),
    db: Session = Depends(get_db)
):

    statement = select(Task)

    # Filter by completion status
    if completed is not None:
        statement = statement.where(
            Task.completed == completed
        )

    # Filter by priority
    if priority is not None:
        statement = statement.where(
            Task.priority == priority
        )

    # Search by task title
    if search is not None:
        statement = statement.where(
            Task.title.ilike(f"%{search}%")
        )

    statement = statement.order_by(Task.id)

    tasks = db.scalars(statement).all()

    return tasks


# ==========================================
# 3. GET SINGLE TASK (GET)
# ==========================================

@app.get(
    "/tasks/{task_id}",
    response_model=TaskRead,
    tags=["Tasks"]
)
def get_task(
    task_id: int,
    db: Session = Depends(get_db)
):

    task = db.get(Task, task_id)

    if task is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )

    return task


# ==========================================
# 4. REPLACE TASK (PUT)
# ==========================================

@app.put(
    "/tasks/{task_id}",
    response_model=TaskRead,
    tags=["Tasks"]
)
def replace_task(
    task_id: int,
    payload: TaskReplace,
    db: Session = Depends(get_db)
):

    task = db.get(Task, task_id)

    if task is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )

    # Replace all writable fields
    updated_data = payload.model_dump()

    for field, value in updated_data.items():
        setattr(task, field, value)

    db.commit()

    db.refresh(task)

    return task


# ==========================================
# 5. PARTIAL UPDATE (PATCH)
# ==========================================

@app.patch(
    "/tasks/{task_id}",
    response_model=TaskRead,
    tags=["Tasks"]
)
def update_task(
    task_id: int,
    payload: TaskPatch,
    db: Session = Depends(get_db)
):

    task = db.get(Task, task_id)

    if task is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )

    # Extract only fields supplied by the client
    updated_data = payload.model_dump(
        exclude_unset=True
    )

    # Update only supplied fields
    for field, value in updated_data.items():
        setattr(task, field, value)

    db.commit()

    db.refresh(task)

    return task


# ==========================================
# 6. DELETE TASK (DELETE)
# ==========================================

@app.delete(
    "/tasks/{task_id}",
    status_code=status.HTTP_204_NO_CONTENT,
    tags=["Tasks"]
)
def delete_task(
    task_id: int,
    db: Session = Depends(get_db)
):

    task = db.get(Task, task_id)

    if task is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )

    db.delete(task)

    db.commit()

    return Response(
        status_code=status.HTTP_204_NO_CONTENT
    )


# ==========================================
# ROOT ENDPOINT
# ==========================================

@app.get("/", tags=["Health"])
def root():

    return {
        "message": "Todo Task Management API is running",
        "status": "success"
    }

        
    

    
   
