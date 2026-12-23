from datetime import datetime


def parse_timestamp(ts):
    if not ts:
        return None

    try:
        dt = datetime.fromisoformat(ts.replace('Z', '+00:00'))
        return dt.isoformat()
    except ValueError:
        pass

    try:
        dt = datetime.strptime(ts, "%m/%d/%Y %I:%M %p")
        return dt.isoformat()
    except ValueError:
        pass

    return None
