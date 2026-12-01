# US spam call CSV

Daily CSV of recent US unwanted-call numbers for SpamBlocker.

Source: FCC Consumer Complaints Data, "Unwanted Calls" (`3xyp-aqkj`, public domain).

- `dist/blocklist.csv` has a `pattern` header and `+1NXXNXXXXXX` numbers.
- The update script keeps the last 90 days of complaints, deduplicated.
- GitHub Actions refreshes it daily at 06:15 UTC.

Raw URL:

```text
https://raw.githubusercontent.com/PipettingBeaver/us-spam-csv/main/dist/blocklist.csv
```
