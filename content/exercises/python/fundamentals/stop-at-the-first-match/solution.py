def first_error(lines):
    return next((line for line in lines if "ERROR" in line), None)
