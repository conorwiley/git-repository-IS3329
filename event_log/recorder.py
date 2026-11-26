import json
from datetime import datetime, timezone
from pathlib import Path

LOG_FILE = Path(__file__).resolve().parent.parent / "logs" / "events.jsonl"
BLOCKED_KEYS = {"notes"}


def record_event(event: dict, log_file: Path = LOG_FILE) -> dict:
    safe_event = {key: value for key, value in event.items() if key not in BLOCKED_KEYS}
    safe_event["timestamp"] = datetime.now(timezone.utc).isoformat()

    log_file.parent.mkdir(parents=True, exist_ok=True)
    with open(log_file, "a", encoding="utf-8") as f:
        f.write(json.dumps(safe_event) + "\n")

    return safe_event