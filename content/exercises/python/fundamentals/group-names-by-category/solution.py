from collections import defaultdict


def problem_2_group_by_category(items):
    final = defaultdict(list)
    for item in items:
        final[item['category']].append(item['name'])
    return dict(final)
