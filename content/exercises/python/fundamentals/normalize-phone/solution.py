import re


def normalize_phone(phone):
    digits = re.sub(r'\D', '', str(phone))

    if len(digits) == 10:
        return f"+1{digits}"
    elif len(digits) == 11 and digits[0] == '1':
        return f"+{digits}"

    return phone
