from datetime import datetime
from week1 import SAMPLE_LEAVES

DATE_FMT = "%Y-%m-%d"


def validate_leave(entry: dict) -> bool:
    """Raises ValueError if dates are missing, wrong format, or start >= end."""
    try:
        start = datetime.strptime(entry["start"], DATE_FMT)
        end = datetime.strptime(entry["end"], DATE_FMT)
    except (ValueError, KeyError):
        raise ValueError(f"Invalid date format in entry: {entry}")
    if start >= end:
        raise ValueError(f"start must be before end: {entry['start']} >= {entry['end']}")
    return True


class Week2:
    DATE_FMT = DATE_FMT

    def validate(self, entry: dict) -> bool:
        return validate_leave(entry)

    def run(self):
        valid = 0
        for leave in SAMPLE_LEAVES:
            try:
                self.validate(leave)
                valid += 1
            except ValueError as e:
                print(f"INVALID: {e}")
        print(f"Validation: {valid}/{len(SAMPLE_LEAVES)} records passed")

        # demo: bad record
        bad = {"employee": "Test", "team": "HR", "start": "2024-05-10", "end": "2024-05-01", "approved": False}
        try:
            self.validate(bad)
        except ValueError as e:
            print(f"Expected error caught: {e}")


if __name__ == "__main__":
    Week2().run()
