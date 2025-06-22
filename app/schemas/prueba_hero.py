#tabla de muchos
from typing import Optional
from sqlmodel import SQLModel, Field

class Hero_test_Base(SQLModel):
    name: str = Field(index=True)
    secret_name: str
    age: Optional[int] = Field(default=None, index=True)

class Hero_test_Create(Hero_test_Base):
    pass

class Hero_test_Public(Hero_test_Base):
    id: int

class Hero_test_Update(SQLModel):
    name: Optional[str] = None
    secret_name: Optional[str] = None
    age: Optional[int] = None