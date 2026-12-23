def walk(category: dict):
    yield category["name"]
    for child in category.get("children", []):
        walk(child)
