import unittest
from datetime import datetime, timedelta, timezone
from unittest.mock import patch

from timeline import (
    DEFAULT_GAME_START,
    DEFAULT_REAL_START,
    game_to_real,
    load_timeline,
    parse_date_input,
    parse_timeline_datetime,
    real_to_game,
)


class TimelineTests(unittest.TestCase):
    def test_real_time_advances_game_time_at_three_days_per_day(self):
        result = real_to_game(
            DEFAULT_REAL_START + timedelta(days=1),
            DEFAULT_REAL_START,
            DEFAULT_GAME_START,
        )

        self.assertEqual(result, DEFAULT_GAME_START + timedelta(days=3))

    def test_game_time_converts_back_to_real_time(self):
        target = DEFAULT_GAME_START + timedelta(days=15, hours=12)

        result = game_to_real(target, DEFAULT_REAL_START, DEFAULT_GAME_START)

        self.assertEqual(
            result,
            DEFAULT_REAL_START + timedelta(days=5, hours=4),
        )

    def test_date_input_without_timezone_uses_utc(self):
        result = parse_date_input("October 31", default_year=2027)

        self.assertEqual(result, datetime(2027, 10, 31, tzinfo=timezone.utc))

    def test_date_input_with_timezone_is_converted_to_utc(self):
        result = parse_date_input("2027-10-31 09:00 -0500", default_year=2027)

        self.assertEqual(result, datetime(2027, 10, 31, 14, tzinfo=timezone.utc))

    def test_timeline_settings_require_timezone_offsets(self):
        with self.assertRaisesRegex(ValueError, "timezone offset"):
            parse_timeline_datetime("REAL_START", "2026-01-18T17:07:00")

    def test_environment_can_override_timeline_defaults(self):
        with patch.dict(
            "os.environ",
            {
                "REAL_START": "2026-02-01T00:00:00+00:00",
                "GAME_START": "2012-01-01T00:00:00+00:00",
            },
        ):
            real_start, game_start = load_timeline()

        self.assertEqual(real_start, datetime(2026, 2, 1, tzinfo=timezone.utc))
        self.assertEqual(game_start, datetime(2012, 1, 1, tzinfo=timezone.utc))


if __name__ == "__main__":
    unittest.main()
