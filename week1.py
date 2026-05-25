SAMPLE_LEAVES = [
    {"employee": "Alice Johnson", "team": "Engineering", "start": "2024-01-15", "end": "2024-01-20", "approved": True},
    {"employee": "Bob Smith",     "team": "Marketing",   "start": "2024-02-01", "end": "2024-02-10", "approved": True},
    {"employee": "Carol White",   "team": "Engineering", "start": "2024-03-05", "end": "2024-03-12", "approved": False},
    {"employee": "David Brown",   "team": "HR",          "start": "2024-04-10", "end": "2024-04-15", "approved": True},
    {"employee": "Eve Davis",     "team": "Marketing",   "start": "2024-05-20", "end": "2024-06-05", "approved": True},
    {"employee": "Frank Miller",  "team": "Engineering", "start": "2024-06-01", "end": "2024-06-08", "approved": True},
    {"employee": "Grace Wilson",  "team": "HR",          "start": "2024-07-15", "end": "2024-07-25", "approved": False},
    {"employee": "Henry Moore",   "team": "Engineering", "start": "2024-08-01", "end": "2024-08-15", "approved": True},
    {"employee": "Ivy Taylor",    "team": "Marketing",   "start": "2024-09-10", "end": "2024-09-20", "approved": True},
    {"employee": "Jack Anderson", "team": "HR",          "start": "2024-10-05", "end": "2024-10-12", "approved": True},
    {"employee": "Alice Johnson", "team": "Engineering", "start": "2024-11-01", "end": "2024-11-10", "approved": True},
    {"employee": "Bob Smith",     "team": "Marketing",   "start": "2024-12-20", "end": "2024-12-31", "approved": True},
]


class Week1:
    def __init__(self):
        self.leaves = list(SAMPLE_LEAVES)

    def run(self):
        print(f"Leave requests loaded: {len(self.leaves)}")
        print("\nFirst 3 records:")
        for leave in self.leaves[:3]:
            print(f"  {leave['employee']} ({leave['team']}): "
                  f"{leave['start']} → {leave['end']}, approved={leave['approved']}")


if __name__ == "__main__":
    Week1().run()
