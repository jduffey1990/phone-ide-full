def first_error(lines):
    errors = [line for line in lines if "ERROR" in line]
    return errors[0] if errors else None
