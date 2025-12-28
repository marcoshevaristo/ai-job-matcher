from sqlmodel import SQLModel, Field
from typing import Optional
from datetime import datetime

class job_application(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    company: str
    position: str
    description: str
    status: str = "applied"
    created_at: datetime = Field(default_factory=datetime.utcnow)
