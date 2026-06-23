from datetime import date
from typing import Optional


class Date:
    date: date
    timezone: Optional[str]


class File:
    content_type: str
    path: str


class URI:
    pass


class MultiLanguageProperty:
    def __init__(self, texts: dict[str, str]) -> None:
        self.texts = texts
