from pydantic import BaseModel, Field

class CustomOne(BaseModel):
    pid: int = Field(...,gt=0)
    name : str =Field(...,min_length=3)
    number : int =Field(...,gt=0)
