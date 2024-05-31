from typing import Optional
from sqlmodel import Field, SQLModel

class Prueba(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    hola: str
