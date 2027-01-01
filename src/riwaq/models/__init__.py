
from .academia import *
from .curriculum import *
from .domains import *
from .teaching import *
from .pedagogy import *

type Model = ( StudentBase
              | GroupBase
              | SectionBase
              | AcademicLevelBase
              | UniversityBase
              | DegreeProgramBase
              | DomaineBase
              | CourseBase
              | DegreeProgramBase
              | CourseBase
              | CourseOfferingBase
              | SemesterBase
              | ProgramOfferingBase
              | CourseTeacherBase
              | CourseAssistantBase
              | ProfessorBase )
