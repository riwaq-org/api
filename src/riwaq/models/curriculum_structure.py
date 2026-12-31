
from sqlmodel import SQLModel

# -------------- CURRICULUM STRUCTURE --------------


class CourseBase(SQLModel):
    name: str
    acronyme: str


class CourseOfferingBase(SQLModel):
    num_td: int
    num_tp: int
    coef: int

    course: CourseBase


class SemesterBase(SQLModel):
    number: int

    courses: list[CourseOfferingBase]


class DegreeProgramBase(SQLModel):
    name: str
    acronyme: str | None
    cycle: str
    type: str # Professionel, Academic


