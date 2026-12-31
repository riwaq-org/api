
from sqlmodel import SQLModel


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


