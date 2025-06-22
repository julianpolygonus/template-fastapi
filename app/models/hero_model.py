#tabla de muchos
from sqlmodel import Field, Relationship
from app.schemas.hero import HeroBase
from app.models.team_model import Team

class Hero(HeroBase, table=True):
    id: int | None = Field(default=None, primary_key=True)
    team: Team | None = Relationship(back_populates="heroes")