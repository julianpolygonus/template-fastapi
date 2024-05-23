# Importaciones relacionadas con los tipos de datos
from typing import Optional
from datetime import datetime
from pydantic import validator
# Importaciones relacionados son orm sqlmodel y sqlalchemy
from sqlmodel import  Field, Relationship
# Importaciones relacionados con modelos y esquemas
from app.schemas.usuario import UsuarioInDB, roles

class Usuario(UsuarioInDB, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    is_active: bool = Field(default=False)
    is_root: bool = Field(default=False)
    fecha_hora_creacion: datetime = Field(default_factory=datetime.now)
    fecha_hora_actualizacion: datetime = Field(default_factory=datetime.now)
    
    # validadores
    @validator('is_root',pre=True,always=True)
    def validar(cls, v, values, **kwargs):
        if "rol" in values and values["rol"] == roles.administrador:
            v=True
        return v