from pydantic import BaseModel,Field
from datetime import date, datetime
from typing import Literal


class TaskUpdate(BaseModel):

    title: str | None = Field(
        default=None,
        min_length=3,
        max_length=200
    )

    description: str | None = None

    status: Literal[
        "pending",
        "in_progress",
        "completed"
    ] | None = None

    priority: Literal[
        "low",
        "medium",
        "high"
    ] | None = None

    due_date: date | None = None