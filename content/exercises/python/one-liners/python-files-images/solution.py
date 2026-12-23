def python_files(names: list[str]) -> list[str]:
    return [line for line in names if line.endswith(".py")]


def images(names: list[str]) -> list[str]:
    return [name for name in names if name.endswith(('.png', '.jpg', '.gif'))]
