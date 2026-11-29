from fastapi import APIRouter ,Depends,HTTPException
from sqlalchemy.orm import Session 

from app.database.connection import get_db
from app.models.task_models import Task
from app.schemas.taskcreate_schema import (TaskCreate,)
from app.schemas.taskresponse_schema import TaskResponse

router=APIRouter(prefix="/tasks",tags=['Tasks'])


@router.post("/",response_model=TaskResponse,status_code=201)
def create_task(
    task_data:TaskCreate,
    db:Session=Depends(get_db)
):
    