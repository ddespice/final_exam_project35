from typing import Generator
from week6 import LeaveManager


def leaves_by_team(mgr: LeaveManager, team: str) -> Generator[dict, None, None]:
    """Yields leave requests for the given team one by one."""
    for leave in mgr.all():
        if leave["team"] == team:
            yield leave


class Week7:
    TEAMS = ["Engineering", "Marketing", "HR"]

    def run(self):
        mgr = LeaveManager()
        for team in self.TEAMS:
            items = list(leaves_by_team(mgr, team))
            print(f"\n{team} ({len(items)} request(s)):")
            for item in items:
                print(f"  {item['employee']}: {item['start']} → {item['end']}, "
                      f"approved={item['approved']}")


if __name__ == "__main__":
    Week7().run()
