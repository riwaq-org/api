
from sqlmodel import SQLModel


class DomaineBase(SQLModel):
    name: str
    acronyme: str

    filieres: list[FiliereBase]


class FiliereBase(SQLModel):
    name: str

    degreePrograms: list[DegreeProgramBase]


class DegreeProgramBase(SQLModel):
    name: str
    acronyme: str | None
    cycle: str
    type: str  # Professionel, Academic
