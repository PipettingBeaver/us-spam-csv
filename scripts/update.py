#!/usr/bin/env python3
import os
import sys
import urllib.parse
import urllib.request
from datetime import datetime, timedelta, timezone

OUT = os.path.join(os.path.dirname(__file__), "..", "dist", "blocklist.csv")
DAYS = 90
BASE = "https://opendata.fcc.gov/resource/3xyp-aqkj.csv"


def build_url(since: str) -> str:
    params = {
        "$select": "'+1' || replace(caller_id_number,'-','') as pattern",
        "$where": (
            "issue='Unwanted Calls' AND caller_id_number != 'None' "
            f"AND issue_date > '{since}'"
        ),
        "$group": "pattern",
        "$limit": "5000000",
    }
    return BASE + "?" + urllib.parse.urlencode(params)


def main() -> int:
    since = (datetime.now(timezone.utc) - timedelta(days=DAYS)).strftime(
        "%Y-%m-%dT00:00:00"
    )
    url = build_url(since)
    req = urllib.request.Request(url, headers={"User-Agent": "us-spam-csv/1.0"})
    with urllib.request.urlopen(req, timeout=120) as resp:
        data = resp.read()
    if not data.startswith(b'"pattern"'):
        print("unexpected response", file=sys.stderr)
        print(data[:200], file=sys.stderr)
        return 1
    lines = data.splitlines()
    if len(lines) < 2:
        print("empty blocklist", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    with open(OUT, "wb") as f:
        f.write(data)
    print(f"wrote {len(lines) - 1} numbers to {OUT}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
