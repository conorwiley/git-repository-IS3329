import json

from event_log import record_event


def test_record_event_never_saves_notes(tmp_path):
    log_file = tmp_path / "events.jsonl"
    saved = record_event({"type": "test", "notes": "size 9, knee pain"}, log_file)

    assert "notes" not in saved
    assert "knee pain" not in log_file.read_text(encoding="utf-8")


def test_record_event_appends_one_line_per_event(tmp_path):
    log_file = tmp_path / "events.jsonl"
    record_event({"type": "first"}, log_file)
    record_event({"type": "second"}, log_file)

    lines = log_file.read_text(encoding="utf-8").splitlines()
    assert [json.loads(line)["type"] for line in lines] == ["first", "second"]