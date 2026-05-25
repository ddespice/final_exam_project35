import json

import pandas as pd

from week8 import Week8


class Week9:
    def _ensure_data(self) -> pd.DataFrame:
        if not Week8.OUTPUT.exists():
            Week8().run()
        payload = json.loads(Week8.OUTPUT.read_text())
        df = pd.DataFrame(payload["leaves"])
        df["start"] = pd.to_datetime(df["start"])
        df["end"] = pd.to_datetime(df["end"])
        df["days"] = (df["end"] - df["start"]).dt.days
        return df

    def run(self):
        df = self._ensure_data()
        print(f"Records loaded: {len(df)}")
        print(f"\nLeave duration stats (calendar days):")
        print(f"  min:    {df['days'].min()}")
        print(f"  max:    {df['days'].max()}")
        print(f"  mean:   {df['days'].mean():.1f}")
        print(f"  median: {df['days'].median():.1f}")
        print(f"  total:  {df['days'].sum()}")


if __name__ == "__main__":
    Week9().run()
