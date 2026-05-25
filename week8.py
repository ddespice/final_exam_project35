import json
from datetime import datetime
from pathlib import Path

from week6 import LeaveManager

OUTPUT = Path("outputs/leaves.json")


class Week8:
    OUTPUT = OUTPUT

    def run(self):
        OUTPUT.parent.mkdir(exist_ok=True)
        mgr = LeaveManager()
        payload = {
            "version": "1.0",
            "generated_at": datetime.now().isoformat(),
            "total": len(mgr),
            "leaves": mgr.all(),
        }
        OUTPUT.write_text(json.dumps(payload, indent=2, ensure_ascii=False))
        print(f"Exported {len(mgr)} records → {OUTPUT}")


if __name__ == "__main__":
    Week8().run()
