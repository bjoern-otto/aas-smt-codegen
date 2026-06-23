import datetime


class File:
    content_type: str
    uri: str


class TimeZoneOffset:
    hours: int = 0
    minutes: int = 0
    seconds: int = 0


class DateWithTimeZone:
    # We assume a default prec
    date: datetime.date
    time_zone: datetime.timezone = datetime.timezone.utc
