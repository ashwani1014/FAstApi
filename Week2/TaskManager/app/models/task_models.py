from sqlalchemy import  Column, Integer,String,Text,Date,DateTime
from sqlalchemy.sql import func
from sqlalchemy.orm import Mapped, mapped_column
from datetime import date, datetime
from app.database.connection import Base

class Task(Base):
    __tablename__='Tasks'
    
    id:Mapped[int]=mapped_column(Integer,primary_key=True,index=True)
    
    title: Mapped[str] = mapped_column(
    String(200),
    nullable=False
)
    description: Mapped[str | None] = mapped_column(
    Text,
    nullable=True
)
    status: Mapped[str] = mapped_column(
    String(50),
    default="pending",
    nullable=False
)
    priority :Mapped[str]= mapped_column(
        String(50),
        default="medium",
        nullable=False
    )
    
    due_date: Mapped[date | None] = mapped_column(
    Date,
    nullable=True
)

    created_time: Mapped[datetime] = mapped_column(
    DateTime,
    server_default=func.now()
)
    
    
    
    