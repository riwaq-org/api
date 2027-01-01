
from pydantic import BaseModel

from riwaq.seeding.hardcoded import DOMAINS, PEDAGOGICAL_STRUCTURE_CFG, DEGREE_PROGRAMS
from riwaq.seeding.factories import AcademicLevelFactory, DomaineFactory

import json


with open("collections/domains.json", "w") as f:
    json.dump(
        {
            "meta": {
                "collectionName": "domains",
                # "aggregated": False,
                # "aggregatedBy": None,
            },
            "data": [
                DomaineFactory.build(**domain, factory_use_construct=False)
                for domain in DOMAINS
            ],
        },
        f,
        indent=2,
        ensure_ascii=False,
        default=lambda o: o.model_dump() if isinstance(o, BaseModel) else str(o)
    )


with open("collections/pedagogy.json", "w") as f:
    json.dump(
        {
            "meta": {
                "collectionName": "academic_levels",
                # "aggregated": True,
                # "aggregatedBy": {"model": "Specialty", "field": "acronyme"},
            },
            "data": {
                prg["acronyme"]: AcademicLevelFactory.of_degreeProgram(prg["acronyme"])
                for prg in DEGREE_PROGRAMS
            },
        },
        f,
        indent=2,
        ensure_ascii=False,
        default=lambda o: o.model_dump() if isinstance(o, BaseModel) else str(o)
    )
