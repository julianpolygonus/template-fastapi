#tabla de uno
from app.schemas.team import TeamBase
from sqlmodel import Field, Relationship

class Team(TeamBase, table=True):
    id: int | None = Field(default=None, primary_key=True)
    heroes: list["Hero"] = Relationship(back_populates="team")
