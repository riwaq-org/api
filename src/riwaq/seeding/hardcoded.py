
from riwaq.bases import Model, DegreeProgramBase

UNIVERSITIES = [
    {
        "name": "Université M'Hamed Bougara de Boumerdès",
    }
]

DEGREE_PROGRAMS = [
    {
        "name": "SCIENCES ET TECHNOLOGIES",
        "acronyme": "ST",
        "cycle": "Licence",
    },
    {
        "name": "Intelligence Artificiel Applique",
        "acronyme": "I2A",
        "cycle": "Master",
    },
]

PEDAGOGICAL_STRUCTURE_CFG = {
    "ST": [
        {
            "nb_sections_per_academicLevel": 3,
            "nb_groups_per_section": 5,
            "nb_students_per_group": 25,
        },
        {
            "nb_sections_per_academicLevel": 2,
            "nb_groups_per_section": 5,
            "nb_students_per_group": 25,
        },
    ],
    "I2A": [
        {
            "nb_sections_per_academicLevel": 1,
            "nb_groups_per_section": 5,
            "nb_students_per_group": 25,
        },
        {
            "nb_sections_per_academicLevel": 1,
            "nb_groups_per_section": 4,
            "nb_students_per_group": 25,
        },
    ]
}
# specialty_acronyme -> array of semester objects
SEMESTERS = {
    "ST": [
        {
            "number": 1,
            "courses": [
                {
                    "name": "Algorithmique - Informatique",
                    "acronyme": "ALGO",
                    "coef": 2,
                    "numTP": 1,
                    "numTD": 0,
                },
                {
                    "name": "Bureautique",
                    "acronyme": "BUR",
                    "coef": 1,
                    "numTP": 1,
                    "numTD": 0,
                },
                {
                    "name": "Chimie I",
                    "acronyme": "CHM1",
                    "coef": 3,
                    "numTP": 1,
                    "numTD": 1,
                },
                {
                    "name": "Physique I",
                    "acronyme": "PHY1",
                    "coef": 3,
                    "numTP": 1,
                    "numTD": 1,
                },
                {
                    "name": "Mathematique I",
                    "acronyme": "MATH1",
                    "coef": 3,
                    "numTP": 1,
                    "numTD": 1,
                },
                {
                    "name": "Methodologie de la redaction I",
                    "acronyme": "MDR1",
                    "coef": 1,
                    "numTP": 0,
                    "numTD": 0,
                },
                {
                    "name": "Techniques de Communication et d'Expression I",
                    "acronyme": "TCE1",
                    "coef": 1,
                    "numTP": 1,
                    "numTD": 0,
                },
                {
                    "name": "Metier en Science et Technologie I",
                    "acronyme": "MST1",
                    "coef": 1,
                    "numTP": 0,
                    "numTD": 0,
                },
            ],
        },
        {
            "number": 2,
            "courses": [
                {
                    "name": "Bureautique",
                    "acronyme": "BUR",
                    "coef": 2,
                    "numTP": 1,
                    "numTD": 0,
                },
                {
                    "name": "Chimie II",
                    "acronyme": "CHM2",
                    "coef": 3,
                    "numTP": 1,
                    "numTD": 1,
                },
                {
                    "name": "Physique II",
                    "acronyme": "PHY2",
                    "coef": 3,
                    "numTP": 1,
                    "numTD": 1,
                },
                {
                    "name": "Mathematique II",
                    "acronyme": "MATH2",
                    "coef": 3,
                    "numTP": 1,
                    "numTD": 1,
                },
                {
                    "name": "Methodologie de la redaction II",
                    "acronyme": "MDR2",
                    "coef": 1,
                    "numTP": 0,
                    "numTD": 0,
                },
                {
                    "name": "Techniques de Communication et d'Expression II",
                    "acronyme": "TCE2",
                    "coef": 1,
                    "numTP": 0,
                    "numTD": 0,
                },
                {
                    "name": "Metier en Science et Technologie II",
                    "acronyme": "MST2",
                    "coef": 1,
                    "numTP": 0,
                    "numTD": 0,
                },
            ],
        },
    ],
    "I2A": [
        {
            "number": 1,
            "courses": [
                {
                    "name": "Data Science in Python",
                    "acronyme": "DSP",
                    "coef": 2,
                    "numTP": 1,
                    "numTD": 0,
                },
                {
                    "name": "Traitement et Analyse D'image",
                    "acronyme": "TAI",
                    "coef": 3,
                    "numTP": 1,
                    "numTD": 0,
                },
                {
                    "name": "Machine Learning",
                    "acronyme": "ML",
                    "coef": 3,
                    "numTP": 1,
                    "numTD": 0,
                },
                {
                    "name": "Résaux avancées",
                    "acronyme": "RA",
                    "coef": 3,
                    "numTP": 1,
                    "numTD": 0,
                },
                {
                    "name": "Base de Donnée avancées",
                    "acronyme": "BDA",
                    "coef": 3,
                    "numTP": 1,
                    "numTD": 0,
                },
            ],
        },
        {
            "number": 2,
            "courses": [
                {
                    "name": "Deep Learning",
                    "acronyme": "DL",
                    "coef": 3,
                    "numTP": 1,
                    "numTD": 0,
                },
                {
                    "name": "Méthod de conception avancées",
                    "acronyme": "MCA",
                    "coef": 2,
                    "numTP": 0,
                    "numTD": 1,
                },
                {
                    "name": "Optimization et métaheuristiques",
                    "acronyme": "OM",
                    "coef": 3,
                    "numTP": 1,
                    "numTD": 0,
                },
                {
                    "name": "Processus numtiques",
                    "acronyme": "PS",
                    "coef": 2,
                    "numTP": 0,
                    "numTD": 1,
                },
                {
                    "name": "Algorithmique avancée et complexité",
                    "acronyme": "AAC",
                    "coef": 2,
                    "numTP": 1,
                    "numTD": 0,
                },
                {
                    "name": "Calcul haute performance",
                    "acronyme": "CHP",
                    "coef": 2,
                    "numTP": 1,
                    "numTD": 0,
                },
                {
                    "name": "WEB avancé et micro-services",
                    "acronyme": "WAM",
                    "coef": 2,
                    "numTP": 1,
                    "numTD": 0,
                },
                {
                    "name": "Séminaire et Workshops",
                    "acronyme": "SW",
                    "coef": 1,
                    "numTP": 0,
                    "numTD": 0,
                },
            ],
        },
    ],
}
