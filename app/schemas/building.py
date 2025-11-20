from pydantic import BaseModel, Field

class BuildingBase(BaseModel):
    address: str
    latitude: float
    longitude: float

class BuildingRead(BuildingBase):
    id: int

    class Config:
        from_attributes = True
