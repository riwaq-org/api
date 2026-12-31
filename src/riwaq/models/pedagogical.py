

from sqlmodel import SQLModel


# -------------- PEDAGOGICAL STRUCTURE --------------

class StudentBase(SQLModel):
    surname: str
    name: str
    matricule: str
    email: str


class GroupBase(SQLModel):
    number: int

    students: list[StudentBase]


class SectionBase(SQLModel):
    identifier: str

    groups: list[GroupBase]


class AcademicLevelBase(SQLModel):
    level: int

    sections: list[SectionBase]


