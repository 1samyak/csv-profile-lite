"""Streaming CSV column profiler."""
import argparse
import csv
import json
import math


def profile(stream):
    reader = csv.reader(stream)
    header = next(reader, None)
    if not header or any(not name.strip() for name in header) or len(set(header)) != len(header):
        raise ValueError("expected a nonempty header with unique names")
    columns = {name: {"present": 0, "blank": 0, "numeric": 0, "min": None, "max": None} for name in header}
    rows = 0
    for row in reader:
        if not row:
            continue
        if len(row) != len(header):
            raise ValueError(f"row {reader.line_num}: unexpected number of fields")
        rows += 1
        for name, raw in zip(header, row):
            stats = columns[name]
            raw = raw.strip()
            if not raw:
                stats["blank"] += 1
                continue
            stats["present"] += 1
            try:
                n = float(raw)
            except ValueError:
                continue
            if not math.isfinite(n):
                continue
            stats["numeric"] += 1
            stats["min"] = n if stats["min"] is None else min(n, stats["min"])
            stats["max"] = n if stats["max"] is None else max(n, stats["max"])
    return {"rows": rows, "columns": columns}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("file")
    args = p.parse_args()
    try:
        with open(args.file, encoding="utf-8-sig", newline="") as stream:
            print(json.dumps(profile(stream), indent=2))
    except (OSError, ValueError, csv.Error) as exc:
        p.error(str(exc))


if __name__ == "__main__":
    main()
