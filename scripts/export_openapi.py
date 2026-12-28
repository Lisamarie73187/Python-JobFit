"""Write FastAPI's OpenAPI schema to web/openapi.json, so the front end can generate its types.

Run with: uv run python -m scripts.export_openapi  (or from web/: npm run gen:api)
No server needed: the schema comes straight from the app object.
"""

import json
from pathlib import Path

from app.main import app

OUT = Path(__file__).parent.parent / "web" / "openapi.json"


def main() -> None:
    OUT.write_text(json.dumps(app.openapi(), indent=2) + "\n")
    print(f"wrote {OUT}")


if __name__ == "__main__":
    main()
