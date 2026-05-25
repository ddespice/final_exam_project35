from week9 import Week9


class Week11:
    def run(self):
        df = Week9()._ensure_data()
        by_team = (
            df.groupby("team")
            .agg(
                requests=("days", "count"),
                total_days=("days", "sum"),
                avg_days=("days", "mean"),
                approved_count=("approved", "sum"),
            )
            .round(1)
            .sort_values("total_days", ascending=False)
        )
        print("Leave stats by team:")
        print(by_team.to_string())


if __name__ == "__main__":
    Week11().run()
