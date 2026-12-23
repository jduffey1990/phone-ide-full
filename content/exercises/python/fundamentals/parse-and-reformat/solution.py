from datetime import datetime


def reformat(s):
    return datetime.strptime(s, "%m/%d/%Y").strftime("%Y-%m-%d")
