from pathlib import Path

import matplotlib.pyplot as plt

from week9 import Week9

OUTPUT = Path("outputs/leave_load.png")


class Week13:
    OUTPUT = OUTPUT

    def run(self):
        df = Week9()._ensure_data()

        df["month"] = df["start"].dt.to_period("M").astype(str)
        monthly = df.groupby(["month", "team"]).size().unstack(fill_value=0)

        team_days = df.groupby("team")["days"].sum().sort_values(ascending=False)

        fig, axes = plt.subplots(2, 1, figsize=(10, 8))
        fig.suptitle("Variant 35 — Leave Load Report", fontsize=13, fontweight="bold")

        # top: total days per team
        colors = ["#4c72b0", "#dd8452", "#55a868"]
        axes[0].bar(team_days.index, team_days.values, color=colors)
        axes[0].set_title("Total Leave Days by Team")
        axes[0].set_ylabel("Calendar Days")
        for i, (team, val) in enumerate(team_days.items()):
            axes[0].text(i, val + 0.5, str(val), ha="center", fontsize=10)

        # bottom: monthly request count stacked by team
        monthly.plot(kind="bar", stacked=True, ax=axes[1], color=colors)
        axes[1].set_title("Monthly Leave Requests by Team")
        axes[1].set_xlabel("Month")
        axes[1].set_ylabel("Requests")
        axes[1].tick_params(axis="x", rotation=45)
        axes[1].legend(title="Team")

        plt.tight_layout()
        OUTPUT.parent.mkdir(exist_ok=True)
        plt.savefig(OUTPUT, dpi=100)
        plt.close()
        print(f"Chart saved → {OUTPUT}")


if __name__ == "__main__":
    Week13().run()
