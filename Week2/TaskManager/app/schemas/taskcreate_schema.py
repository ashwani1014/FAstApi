from pydantic import BaseModel, Field, ConfigDict
from datetime import date, datetime
from typing import Literal

# Scehma Pydantic Validation decide what what data your API Accepts and Return 

class TaskCreate(BaseModel):

    title: str = Field(
        min_length=3,
        max_length=200
    )

    description: str | None = None

    status: Literal[
        "pending",
        "in_progress",
        "completed"
    ] = "pending"

    priority: Literal[
        "low",
        "medium",
        "high"
    ] = "medium"

    due_date: date | None = None