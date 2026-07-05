import re


def calculate_ats_score(text):
    """
    Calculates ATS score based on resume sections.
    Returns overall score and section-wise scores.
    """

    text = text.lower()

    sections = {
        "Education": {
            "keywords": ["education", "qualification", "academic"],
            "score": 15
        },

        "Skills": {
            "keywords": ["skills", "technical skills", "technologies"],
            "score": 25
        },

        "Projects": {
            "keywords": ["projects", "project"],
            "score": 20
        },

        "Experience": {
            "keywords": ["experience", "internship", "work experience"],
            "score": 25
        },

        "Certificates": {
            "keywords": ["certificate", "certification", "certificates"],
            "score": 10
        },

        "Achievements": {
            "keywords": ["achievement", "awards"],
            "score": 5
        }
    }

    section_scores = {}
    total_score = 0

    for section, info in sections.items():

        found = False

        for keyword in info["keywords"]:

            if re.search(r"\b" + re.escape(keyword) + r"\b", text):
                found = True
                break

        if found:
            section_scores[section] = 100
            total_score += info["score"]
        else:
            section_scores[section] = 0

    return total_score, section_scores