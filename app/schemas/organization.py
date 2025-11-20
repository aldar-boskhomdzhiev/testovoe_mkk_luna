from typing import List, Optional
from pydantic import BaseModel, Field
from app.schemas.building import BuildingRead
from app.schemas.activity import ActivityRead

class OrganizationPhone(BaseModel):
    phone: str

    class Config:
        from_attributes = True

class OrganizationBase(BaseModel):
    id: int
    name: str
    building_id: int

    class Config:
        from_attributes = True

class OrganizationWithBuilding(OrganizationBase):
    address: str

class OrganizationRead(OrganizationBase):
    id: int
    building: Optional[BuildingRead] = None
    phones: List[OrganizationPhone] = []
    activities: List[ActivityRead] = []

class RectangleCoordinates(BaseModel):
    min_lat: float = Field(..., example=59.90, description="Минимальная широта (latitude)")
    max_lat: float = Field(..., example=59.95, description="Максимальная широта (latitude)")
    min_lon: float = Field(..., example=30.30, description="Минимальная долгота (longitude)")
    max_lon: float = Field(..., example=30.35, description="Максимальная долгота (longitude)")

