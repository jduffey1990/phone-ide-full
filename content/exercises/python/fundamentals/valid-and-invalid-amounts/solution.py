def problem_12_validate_and_convert(data):
    valid = []
    invalid = []
    for row in data:
        try:
            valid.append({**row, 'amount': float(row['amount'])})
        except (TypeError, ValueError):
            invalid.append(row['id'])
    return {'valid': valid, 'invalid': invalid}
