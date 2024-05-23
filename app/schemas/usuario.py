# Importaciones relacionadas con los tipos de datos
from typing import Optional
from datetime import datetime
from pydantic import EmailStr
from enum import Enum
# Importaciones relacionados con orm sqlmodel y sqlalchemy
from sqlmodel import SQLModel, Field

class tipo_id(str,Enum):
    cedula = "cedula"
    cedula_extranjeria = "cedula extranjeria"
    
class roles(str, Enum):
    administrador = "Administrador"
    gestor_academico = "Gestor academico"
    decano = "Decano"
    vicedecano = "Vicedecano"
    coordinador_flexibles = "Coordinador de flexibles"
    coordinador_cursos = "Coordinador de curso"
    coordinador_programa = "Coordinador de programa"
    coordinador_pregrado = "Coordinador de pregrado"
    jefe_educacion_medica = "Jefe de educacion medica"
    jefe_oficina_posgrados = "Jefe de la oficina de posgrados"
    indefinido = "Indefinido"
        
class UsuarioBase(SQLModel):
    primer_nombre: str
    segundo_nombre: Optional[str] = None #opcional
    primer_apellido: str 
    segundo_apellido: Optional[str] = None #opcinal
    tipo_identificacion: tipo_id #campo categorico
    documento: str = Field(index=True, unique=True, regex="^\d+$") #unico
    celular: Optional[str] = Field(default=None, unique=True, regex="^\d+$") #unico
    tipo_vinculacion: str
    cargo: str
    departamento_dependencia: str 
    oficina: Optional[str] = None #opcional
    username: str = Field(index=True, unique=True, min_length=5, max_length=20, regex=r'^[^\s]+$') #unico
    correo: EmailStr = Field(index=True, unique=True) #unico
    rol: roles 
             
class UsuarioCreate(UsuarioBase):
    password: str = Field(min_length=5, max_length=20, regex=r'^[^\s]+$')
    
class UsuarioRead(UsuarioBase):
    id: int
    is_root: bool
    is_active: bool
    fecha_hora_creacion: datetime
    fecha_hora_actualizacion: datetime

class UsuarioInDB(UsuarioBase):
    hashed_password: str