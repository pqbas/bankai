import json
from pathlib import Path

_data = json.loads((Path(__file__).parent.parent / "data.json").read_text())

CARDS: dict[str, dict] = _data["cards"]
TRANSACTIONS: dict[str, list[dict]] = _data["transactions"]
CASES: list[dict] = []
