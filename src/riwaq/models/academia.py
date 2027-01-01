
from sqlmodel import SQLModel

from .curriculum import *
from .domains import *


class UniversityBase(SQLModel):
    name: str
    acronyme: str

    organizationalUnits: list[OrganizationalUnitBase]


class OrganizationalUnitBase(SQLModel):
    name: str
    type: str # faculty, department
    acronyme: str

    programOfferings: list[ProgramOfferingBase]
