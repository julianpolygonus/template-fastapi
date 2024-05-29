#tabla de uno
from sqlmodel import SQLModel, Field

class TeamBase(SQLModel):
    name: str = Field(index=True)
    headquarters: str

class TeamCreate(TeamBase):
    pass

class TeamPublic(TeamBase):
    id: int

class TeamUpdate(SQLModel):
    name: str | None = None
    headquarters: str | None = None

class TeamPublicWithHeroes(TeamPublic):
    heroes: list["HeroPublic"] = []

# Importaciones relacionados con modelos y esquemas
# El codigo siguiente no es elegante, aun asi resuelve el problema de importaciones circulares
from app.schemas.hero import HeroPublic
HeroPublic.update_forward_refs()