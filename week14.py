import json

import uvicorn
from fastapi import FastAPI
from fastapi.responses import FileResponse

from week8 import Week8
from week12 import Week12
from week13 import Week13


class Week14:
    """FastAPI HR summary API — endpoints: /, /leaves, /summary, /chart.png"""

    def __init__(self):
        self.app = FastAPI(title="Variant 35 — Leave Manager HR API")
        self._register_routes()

    def _ensure_leaves(self):
        if not Week8.OUTPUT.exists():
            Week8().run()
        return json.loads(Week8.OUTPUT.read_text())

    def _ensure_report(self):
        if not Week12.OUTPUT.exists():
            Week12().run()
        return json.loads(Week12.OUTPUT.read_text())

    def _register_routes(self):
        @self.app.get("/")
        def index():
            return {
                "variant": 35,
                "topic": "Заявки на отпуск сотрудников",
                "endpoints": ["/leaves", "/summary", "/chart.png"],
            }

        @self.app.get("/leaves")
        def leaves():
            return self._ensure_leaves()

        @self.app.get("/summary")
        def summary():
            return self._ensure_report()

        @self.app.get("/chart.png")
        def chart():
            if not Week13.OUTPUT.exists():
                Week13().run()
            return FileResponse(Week13.OUTPUT, media_type="image/png")

    def run(self, host="127.0.0.1", port=8000):
        print(f"API running at http://{host}:{port}/docs")
        uvicorn.run(self.app, host=host, port=port)


if __name__ == "__main__":
    Week14().run()
