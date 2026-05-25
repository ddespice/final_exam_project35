import json
from datetime import datetime
from pathlib import Path

from week9 import Week9

OUTPUT = Path("outputs/report.json")
CSV_OUTPUT = Path("outputs/report.csv")


class Week12:
    OUTPUT = OUTPUT

    def run(self):
        df = Week9()._ensure_data()

        by_emp = (
            df.groupby("employee")
            .agg(team=("team", "first"), requests=("days", "count"),
                 total_days=("days", "sum"), avg_days=("days", "mean"))
            .round(1)
            .reset_index()
        )
        by_team = (
            df.groupby("team")
            .agg(requests=("days", "count"), total_days=("days", "sum"))
            .reset_index()
        )

        payload = {
            "version": "1.0",
            "generated_at": datetime.now().isoformat(),
            "by_employee": by_emp.to_dict(orient="records"),
            "by_team": by_team.to_dict(orient="records"),
        }
        OUTPUT.parent.mkdir(exist_ok=True)
        OUTPUT.write_text(json.dumps(payload, indent=2, ensure_ascii=False))

        df.to_csv(CSV_OUTPUT, index=False)

        print(f"Report saved → {OUTPUT}")
        print(f"CSV saved    → {CSV_OUTPUT}")
        print("\nBy team:")
        print(by_team.to_string(index=False))


if __name__ == "__main__":
    Week12().run()
