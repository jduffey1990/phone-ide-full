def domains(emails: list) -> set:
    return {e.rsplit("@", 1)[1].lower() for e in emails}
