from typing import Optional, List
from pydantic import BaseModel, Field

class ActivityBase(BaseModel):
    name: str
    parent_id: Optional[int] = None

    class Config:
        from_attributes = True

class ActivityRead(ActivityBase):
    id: int
    children: List["ActivityRead"] = []



ActivityRead.model_rebuild()
