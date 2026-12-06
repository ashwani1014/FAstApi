from fastapi import FastAPI, Depends
from app.database.connection import engine, get_db
from sqlalchemy.orm import Session
from app.database.base import Base
from app.models.task_models import Task
from app.Routers.task_router import router as task_router

app=FastAPI(
    title="TaskManager API",
    description ="Task Management System Backend ",
    version="1.0.0"
)

app.include_router(task_router)


@app.get("/")
def home():
    return{
        "message":"Welcome to the TaskManager API",
        "status":"Running"
    }
    
    
    
@app.get("/health")
def health_check():
    return {
        "status" : "healthy"
    }



    
@app.get("/health/database")
def database_health(db: Session = Depends(get_db)):

    db.execute(text("SELECT 1"))

    return {
        "message": "MySQL connected successfully",
        "status": "Connected"
    }