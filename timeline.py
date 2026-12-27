import os
from datetime import datetime, timedelta, timezone

from dateutil import parser

DEFAULT_REAL_START = datetime(2026, 1, 18, 17, 7, tzinfo=timezone.utc)
DEFAULT_GAME_START = datetime(2011, 1, 21, 17, tzinfo=timezone.utc)
GAME_DAYS_PER_REAL_DAY = 3


def parse_timeline_datetime(name: str, value: str) -> datetime:
    try:
        parsed = datetime.fromisoformat(value)
    except ValueError as error:
        raise ValueError(
            f"{name} must be an ISO 8601 datetime with a timezone offset"
        ) from error

    if parsed.tzinfo is None:
        raise ValueError(f"{name} must include a timezone offset")

    return parsed.astimezone(timezone.utc)


def load_timeline() -> tuple[datetime, datetime]:
    real_start = os.environ.get("REAL_START")
    game_start = os.environ.get("GAME_START")

    return (
        parse_timeline_datetime("REAL_START", real_start)
        if real_start is not None
        else DEFAULT_REAL_START,
        parse_timeline_datetime("GAME_START", game_start)
        if game_start is not None
        else DEFAULT_GAME_START,
    )


def parse_date_input(value: str, default_year: int) -> datetime:
    default = datetime(default_year, 1, 1, tzinfo=timezone.utc)
    parsed = parser.parse(value, default=default)

    if parsed.tzinfo is None:
        return parsed.replace(tzinfo=timezone.utc)

    return parsed.astimezone(timezone.utc)


def real_to_game(
    real_time: datetime,
    real_start: datetime,
    game_start: datetime,
) -> datetime:
    elapsed = real_time - real_start
    return game_start + elapsed * GAME_DAYS_PER_REAL_DAY


def game_to_real(
    game_time: datetime,
    real_start: datetime,
    game_start: datetime,
) -> datetime:
    elapsed = game_time - game_start
    return real_start + elapsed / GAME_DAYS_PER_REAL_DAY
