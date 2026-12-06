from pydantic import BaseModel, Field,ConfigDict
from typing import Literal
from datetime import datetime,date





class TaskResponse(BaseModel):
    

    id: int
    title: str
    description: str | None
    status: str
    priority: str
    due_date: date | None
    created_at: datetime

    model_config = ConfigDict(
        from_attributes=True
    )