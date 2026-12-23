import re


def validate_email(email):
    if not isinstance(email, str):
        return None

    email = email.strip().lower()

    pattern = r'^[a-z0-9._%+-]+@[a-z0-9.-]+\.[a-z]{2,}$'

    if re.match(pattern, email):
        return email
    return None
