from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.models.task_models import Task
from app.database.connection import get_db
 
from app.schemas.taskcreate_schema import TaskCreate
from app.schemas.taskupdate_schema import TaskUpdate
from app.schemas.taskresponse_schema import TaskResponse




router = APIRouter(
    prefix="/tasks",
    tags=["Tasks"]
)

@router.post("/", response_model=TaskResponse, status_code=201)
def create_task(
    task_data: TaskCreate,
    db: Session = Depends(get_db)
):

    new_task = Task(
        title=task_data.title,
        description=task_data.description,
        status=task_data.status,
        priority=task_data.priority,
        due_date=task_data.due_date
    )

    db.add(new_task)
    db.commit()
    db.refresh(new_task)

    return new_task


@router.get("/",response_model=list[TaskResponse])
def get_all_tasks(db:Session=Depends(get_db)):
    tasks=db.query(Task).all()
    
    return tasks



@router.get("/{task_id}",response_model=TaskResponse)
def get_task(task_id:int,db:Session=Depends(get_db)):
    task = db.query(Task).filter(
        Task.id == task_id
    ).first()

    if not task:
        raise HTTPException(
        status_code=404,
        detail="Task not found"
        )

    return task


@router.patch("/{task_id}",response_model=TaskResponse)
def update_task(task_id:int,task_data:TaskUpdate,db:Session=Depends(get_db)):
    task = db.query(Task).filter(
        Task.id == task_id
    ).first()

    if not task:
        raise HTTPException(
        status_code=404,
        detail="Task not found"
        )
        
    update_data=task_data.model_dump(
        exclude_unset=True,
        exclude_none=True
    )
    for key, value in update_data.items():
        setattr(task, key, value)

    db.commit()
    db.refresh(task)

    return task



@router.delete("/{task_id}")
def delete_task(
    task_id:int,
    db:Session=Depends(get_db)
):
    
    task = db.query(Task).filter(
        Task.id == task_id
    ).first()

    if not task:
        raise HTTPException(
        status_code=404,
        detail="Task not found"
        )

    db.delete(task)
    db.commit()

    return {
        "message": "Task deleted successfully"
    }