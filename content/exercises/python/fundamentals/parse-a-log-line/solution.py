def parse_line(line: str) -> dict:
    date, time, level, module, message = line.split(maxsplit=4)
    return {"date": date, "time": time, "level": level, "module": module.strip("[]"), "message": message}
