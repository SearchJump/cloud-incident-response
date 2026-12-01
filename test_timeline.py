import json
import unittest
from pathlib import Path

from timeline import timeline


class TimelineTests(unittest.TestCase):
    def test_fixture_cases_ignore_input_order(self):
        root = Path(__file__).parent
        events = [json.loads(line) for line in (root / "events.jsonl").read_text().splitlines()]
        cases = json.loads((root / "expected-timelines.json").read_text())
        for asset, ids in cases.items():
            with self.subTest(asset=asset):
                self.assertEqual([e["event_id"] for e in timeline(reversed(events), asset)], ids)

    def test_different_offsets_sort_by_instant(self):
        events = [
            {"asset": "a", "event_id": "later", "time": "2026-01-01T10:00:00Z"},
            {"asset": "a", "event_id": "earlier", "time": "2026-01-01T11:00:00+02:00"},
        ]
        self.assertEqual([e["event_id"] for e in timeline(events, "a")], ["earlier", "later"])
