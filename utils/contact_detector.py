import re


def detect_contact_info(text):
    """
    Detect contact information from resume text.
    Returns contact details and availability status.
    """

    # Email
    email_pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}"
    email = re.findall(email_pattern, text)

    # Phone Number (supports Indian & international formats)
    phone_pattern = r"(?:\+91[\-\s]?)?[6-9]\d{9}"
    phone = re.findall(phone_pattern, text)

    # LinkedIn
    linkedin_pattern = r"(https?://)?(www\.)?linkedin\.com/[^\s]+"
    linkedin = re.findall(linkedin_pattern, text)

    # GitHub
    github_pattern = r"(https?://)?(www\.)?github\.com/[^\s]+"
    github = re.findall(github_pattern, text)

    # Portfolio / Website
    website_pattern = r"(https?://[^\s]+)"
    websites = re.findall(website_pattern, text)

    return {

        "Email": email[0] if email else None,

        "Phone": phone[0] if phone else None,

        "LinkedIn": True if linkedin else False,

        "GitHub": True if github else False,

        "Website": websites[0] if websites else None
    }