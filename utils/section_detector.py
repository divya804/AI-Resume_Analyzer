import re

def detect_sections(text):
    """
    Detects important resume sections.
    Returns True if section exists, otherwise False.
    """

    text = text.lower()

    sections = {
        "Education": [
            "education",
            "academic",
            "qualification"
        ],

        "Skills": [
            "skills",
            "technical skills",
            "technologies"
        ],

        "Projects": [
            "projects",
            "project"
        ],

        "Experience": [
            "experience",
            "work experience",
            "internship"
        ],

        "Certificates": [
            "certification",
            "certifications",
            "certificate",
            "certificates"
        ],

        "Achievements": [
            "achievement",
            "achievements",
            "awards"
        ]
    }

    result = {}

    for section, keywords in sections.items():

        found = False

        for keyword in keywords:

            if re.search(r"\b" + re.escape(keyword) + r"\b", text):
                found = True
                break

        result[section] = found

    return result