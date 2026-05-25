from week9 import Week9


class Week10:
    def run(self):
        df = Week9()._ensure_data()
        by_emp = (
            df.groupby("employee")
            .agg(
                team=("team", "first"),
                requests=("days", "count"),
                total_days=("days", "sum"),
                avg_days=("days", "mean"),
            )
            .round(1)
            .sort_values("total_days", ascending=False)
        )
        print("Leave stats by employee:")
        print(by_emp.to_string())


if __name__ == "__main__":
    Week10().run()
