# Importaciones relacionadas con los tipos de datos
from typing import Optional
# Importaciones relacionados con orm sqlmodel y sqlalchemy
from sqlmodel import SQLModel

class Token(SQLModel):
    access_token: str
    token_type: str

class TokenPayload(SQLModel):
    sub: Optional[int] = None