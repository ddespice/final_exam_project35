from week4 import filter_by_month, team_counts
from week5 import LeaveManager as _Base


class LeaveManager(_Base):
    def find_by_employee(self, name: str) -> list:
        return [l for l in self._leaves if l["employee"] == name]

    def pending(self) -> list:
        return [l for l in self._leaves if not l["approved"]]

    def team_summary(self) -> dict:
        return team_counts(self._leaves)

    def by_month(self, month: str) -> list:
        return filter_by_month(self._leaves, month)


class Week6:
    def run(self):
        mgr = LeaveManager()
        print(repr(mgr))

        print("\nTeam summary:", mgr.team_summary())

        alice = mgr.find_by_employee("Alice Johnson")
        print(f"\nAlice Johnson: {len(alice)} request(s)")
        for r in alice:
            print(f"  {r['start']} → {r['end']}, approved={r['approved']}")

        print(f"\nPending: {len(mgr.pending())}")
        print(f"June 2024: {len(mgr.by_month('2024-06'))} request(s)")


if __name__ == "__main__":
    Week6().run()
