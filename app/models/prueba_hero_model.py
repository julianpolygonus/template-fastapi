from app.schemas.prueba_hero import Hero_test_Base
from typing import Optional
from sqlmodel import Field

class Hero_test(Hero_test_Base, table=True):
    id: Optional[int] = Field(default=None, primary_key=True) 