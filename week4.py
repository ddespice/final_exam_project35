from week1 import SAMPLE_LEAVES
from week3 import find_pending


def filter_approved(leaves: list) -> list:
    return [l for l in leaves if l["approved"]]


def filter_by_team(leaves: list, team: str) -> list:
    return [l for l in leaves if l["team"] == team]


def filter_by_month(leaves: list, month: str) -> list:
    """month: 'YYYY-MM' — matches records where start falls in that month."""
    return [l for l in leaves if l["start"][:7] == month]


def team_counts(leaves: list) -> dict:
    counts: dict = {}
    for l in leaves:
        counts[l["team"]] = counts.get(l["team"], 0) + 1
    return counts


class Week4:
    def run(self):
        approved = filter_approved(SAMPLE_LEAVES)
        print(f"Approved: {len(approved)}/{len(SAMPLE_LEAVES)}")

        print("\nTeam breakdown:")
        for team, cnt in sorted(team_counts(SAMPLE_LEAVES).items()):
            print(f"  {team}: {cnt} request(s)")

        aug = filter_by_month(SAMPLE_LEAVES, "2024-08")
        print(f"\nRequests starting in August 2024: {len(aug)}")

        pending = find_pending(SAMPLE_LEAVES)
        print(f"Pending (not approved): {len(pending)}")


if __name__ == "__main__":
    Week4().run()
