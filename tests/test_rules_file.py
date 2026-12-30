import json
from pathlib import Path

RULES_FILE = Path(__file__).parent.parent / "rules" / "rules.json"


def test_rules_file_loads():
    rules = json.loads(RULES_FILE.read_text(encoding="utf-8"))

    assert isinstance(rules, dict)
