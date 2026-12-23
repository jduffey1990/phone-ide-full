def problem_11_type_filter(items, *types):
    return [item for item in items if isinstance(item, types)]
