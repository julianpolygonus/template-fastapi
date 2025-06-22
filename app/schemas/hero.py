#tabla de muchos
from typing import Optional
from sqlmodel import SQLModel, Field

class HeroBase(SQLModel):
    name: str = Field(index=True)
    secret_name: str
    age: int | None = Field(default=None, index=True)
    team_id: int | None = Field(default=None, foreign_key="team.id")

class HeroCreate(HeroBase):
    pass

class HeroPublic(HeroBase):
    id: int
    
class HeroUpdate(SQLModel):
    name: str | None = None
    secret_name: str | None = None
    age: int | None = None
    team_id: int | None = None

class HeroPublicWithTeam(HeroPublic):
    team: Optional["TeamPublic"] = None

# Importaciones relacionados con modelos y esquemas
# El codigo siguiente no es elegante, aun asi resuelve el problema de importaciones circulares
from app.schemas.team import TeamPublic
TeamPublic.update_forward_refs()