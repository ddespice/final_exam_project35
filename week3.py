from week1 import SAMPLE_LEAVES
from week2 import Week2, validate_leave


def add_leave(leaves: list, entry: dict) -> list:
    validate_leave(entry)
    return leaves + [entry]


def find_by_employee(leaves: list, name: str) -> list:
    return [l for l in leaves if l["employee"] == name]


def find_pending(leaves: list) -> list:
    return [l for l in leaves if not l["approved"]]


class Week3:
    def __init__(self):
        self.leaves = list(SAMPLE_LEAVES)
        self._validator = Week2()

    def add(self, entry: dict):
        self._validator.validate(entry)
        self.leaves.append(entry)

    def find(self, name: str) -> list:
        return find_by_employee(self.leaves, name)

    def run(self):
        print(f"Total records: {len(self.leaves)}")

        alice = self.find("Alice Johnson")
        print(f"\nAlice Johnson's requests: {len(alice)}")
        for r in alice:
            print(f"  {r['start']} → {r['end']}, approved={r['approved']}")

        pending = find_pending(self.leaves)
        print(f"\nPending (not approved): {len(pending)}")
        for r in pending:
            print(f"  {r['employee']} ({r['team']}): {r['start']} → {r['end']}")

        new_entry = {
            "employee": "Test User", "team": "HR",
            "start": "2024-12-01", "end": "2024-12-05", "approved": False,
        }
        self.add(new_entry)
        print(f"\nAfter adding 1 record: {len(self.leaves)} total")


if __name__ == "__main__":
    Week3().run()
