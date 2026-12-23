def problem_10_safe_float_conversion(values):
    final = []
    for value in values:
        try:
            final.append(float(value))
        except (TypeError, ValueError):
            final.append(None)
    return final
