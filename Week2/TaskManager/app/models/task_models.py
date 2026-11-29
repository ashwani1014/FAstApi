from sqlalchemy import  Column, Integer,String,Text,Date,DateTime
from sqlalchemy.sql import func

from app.database.connection import Base

class Task(Base):
    __tablename__='Tasks'
    
    id=Column(Integer,primary_key=True,index=True)
    title=Column(String(200),nullable=True)
    description=Column(Text,nullable=True)
    status=Column(String(50),default="pending",nullable=False)

    priority = Column(
        String(50),
        default="medium",
        nullable=False
    )
    
    due_date=Column(Date,nullable=True)
    created_time=Column(DateTime,server_default=func.now())
    
    
    
    
    
    