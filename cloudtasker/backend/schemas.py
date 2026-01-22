from pydantic import BaseModel

class JobCreate(BaseModel):
    name: str

class JobOut(BaseModel):
    id: int
    name: str
    status: str
    class Config:
        orm_mode = True
