
from sqlmodel import SQLModel

from .curriculum_structure import *

# -------------- ACADEMIA STRUCTURE --------------


class DomaineBase(SQLModel):
    name: str
    acronyme: str

    filieres: list[FiliereBase]


class FiliereBase(SQLModel):
    name: str

    degreePrograms: list[DegreeProgramBase]


class ProgramOfferingBase(SQLModel):
    degreeProgram: DegreeProgramBase
    recruitment: str # national, local

    semesters: list[SemesterBase]


class UniversityBase(SQLModel):
    name: str
    acronyme: str

    organizationalUnits: list[OrganizationalUnitBase]


class OrganizationalUnitBase(SQLModel):
    name: str
    type: str # faculty, department
    acronyme: str

    programOfferings: list[ProgramOfferingBase]
