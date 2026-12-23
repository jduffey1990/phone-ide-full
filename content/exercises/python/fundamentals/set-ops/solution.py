def compare_rosters(before, after):
    a, b = set(before), set(after)
    return {
        "shared": sorted(a & b),
        "added": sorted(b - a),
        "removed": sorted(a - b),
    }
