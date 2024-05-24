#tabla de muchos
from sqlmodel import Field, Relationship
from app.schemas.Hero import HeroBase
from app.models.Team import Team

class Hero(HeroBase, table=True):
    id: int | None = Field(default=None, primary_key=True)
    team: Team | None = Relationship(back_populates="heroes")