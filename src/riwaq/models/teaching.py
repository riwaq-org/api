
from .pedagogy import *
from .curriculum import *


class CourseTeacherBase(SQLModel):
    course: CourseOfferingBase
    section: SectionBase


class CourseAssistantBase(SQLModel):
    role: str

    course: CourseOfferingBase
    group: GroupBase


class ProfessorBase(SQLModel):
    surname: str
    name: str
    email: str
    phoneNumber: str

    teachingCourses: list[CourseTeacherBase]
    assistingCourses: list[CourseAssistantBase]
