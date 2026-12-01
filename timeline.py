"""Correlate a synthetic JSONL incident export by asset and UTC time."""

import argparse
import json
from datetime import datetime, timezone
from pathlib import Path


def utc_time(event):
    stamp = datetime.fromisoformat(event["time"].replace("Z", "+00:00"))
    if stamp.utcoffset() is None:
        raise ValueError("Event time must include a UTC offset")
    return stamp.astimezone(timezone.utc)


def timeline(events, asset):
    matches = [event for event in events if event["asset"] == asset]
    return sorted(matches, key=lambda event: (utc_time(event), event["event_id"]))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("asset")
    parser.add_argument("--events", type=Path, default=Path(__file__).with_name("events.jsonl"))
    args = parser.parse_args()
    with args.events.open(encoding="utf-8") as stream:
        events = [json.loads(line) for line in stream if line.strip()]
    for event in timeline(events, args.asset):
        print(json.dumps(event, sort_keys=True))
