
from sqlmodel import SQLModel

from .domains import *

class CourseBase(SQLModel):
    name: str
    acronyme: str


# many-to-many relations
class CourseOfferingBase(SQLModel):
    num_td: int
    num_tp: int
    coef: int

    course: CourseBase


class SemesterBase(SQLModel):
    number: int

    courses: list[CourseOfferingBase]


# many-to-many relations
class ProgramOfferingBase(SQLModel):
    degreeProgram: DegreeProgramBase
    recruitment: str # national, local

    semesters: list[SemesterBase]
