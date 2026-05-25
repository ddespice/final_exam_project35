from week1 import SAMPLE_LEAVES
from week2 import Week2
from week4 import filter_approved, filter_by_team


class LeaveManager:
    def __init__(self, initial_data: list = None):
        self._validator = Week2()
        self._leaves: list = []
        for entry in (initial_data if initial_data is not None else SAMPLE_LEAVES):
            self._add_validated(entry)

    def _add_validated(self, entry: dict):
        self._validator.validate(entry)
        self._leaves.append(dict(entry))

    def add(self, entry: dict):
        self._add_validated(entry)

    def all(self) -> list:
        return list(self._leaves)

    def approved(self) -> list:
        return filter_approved(self._leaves)

    def by_team(self, team: str) -> list:
        return filter_by_team(self._leaves, team)

    def __len__(self) -> int:
        return len(self._leaves)

    def __repr__(self) -> str:
        return f"LeaveManager(total={len(self)}, approved={len(self.approved())})"


class Week5:
    def run(self):
        mgr = LeaveManager()
        print(repr(mgr))
        print(f"\nBy team:")
        for team in ("Engineering", "Marketing", "HR"):
            print(f"  {team}: {len(mgr.by_team(team))}")


if __name__ == "__main__":
    Week5().run()
