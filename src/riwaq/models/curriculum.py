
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
    type: str # Professionel, Academic


# many-to-many relations
# class ProgramOfferingBase(SQLModel):
#     degreeProgram: DegreeProgramBase
#     recruitment: str # national, local
#
#     semesters: list[SemesterBase]


# -------------- CURRICULUM STRUCTURE --------------


class CourseBase(SQLModel):
    name: str
    acronyme: str


# many-to-many relations
# class CourseOfferingBase(SQLModel):
#     num_td: int
#     num_tp: int
#     coef: int
#
#     course: CourseBase


class SemesterBase(SQLModel):
    number: int

    courses: list[CourseOfferingBase]


