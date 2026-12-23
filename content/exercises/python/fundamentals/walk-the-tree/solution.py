def walk(category: dict):
    yield category["name"]
    for child in category.get("children", []):
        yield from walk(child)
