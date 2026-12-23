def problem_8_sort_nested(people):
    return sorted(people, key=lambda x: (x['age'], x['name']))
