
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


# -------------- ACADEMIA STRUCTURE --------------


class UniversityBase(SQLModel):
    name: str


class OrganizationalUnitBase(SQLModel):
    kind: str

    universities: list[UniversityBase]


class DomaineBase(SQLModel):
    name: str


class DomainCoverageBase(SQLModel):
    organizationalUnit: OrganizationalUnitBase
    domain: DomaineBase


class DegreeProgramBase(SQLModel):
    name: str
    acronyme: str
    cycle: str


class CourseBase(SQLModel):
    name: str
    acronyme: str


class CourseOfferingBase(SQLModel):
    num_td: int
    num_tp: int
    coef: int

    semester: SemesterBase
    course: CourseBase


class SemesterBase(SQLModel):
    number: int

    courses: list[CourseOfferingBase]


class ProgramOfferingBase(SQLModel):
    degreeProgram: DegreeProgramBase
    domainCoverage: DomainCoverageBase

    semesters: list[SemesterBase]


# -------------- TEACHING STRUCTURE --------------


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


type Model = ( StudentBase
              | GroupBase
              | SectionBase
              | AcademicLevelBase
              | UniversityBase
              | OrganizationalUnitBase
              | DegreeProgramBase
              | DomaineBase
              | CourseBase
              | DomainCoverageBase
              | DegreeProgramBase
              | CourseBase
              | CourseOfferingBase
              | SemesterBase
              | ProgramOfferingBase
              | CourseTeacherBase
              | CourseAssistantBase
              | ProfessorBase )
