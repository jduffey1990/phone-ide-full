from datetime import date, datetime, timedelta, timezone


def iso_stamp(moment: datetime) -> str:
    return moment.isoformat()
