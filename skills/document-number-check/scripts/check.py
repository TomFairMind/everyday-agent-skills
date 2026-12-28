"""Read-only reconciliation for the example CSV contract. Python 3.9+."""
import argparse
import csv
import io
import json
import re
from pathlib import Path

HEADER = ["line_id", "revision", "amount_cents"]


def read(stream, locations=None):
    rows = csv.reader(stream, strict=True)
    if next(rows, None) != HEADER:
        raise ValueError("Expected exactly " + ",".join(HEADER))
    latest = {}
    count = 0
    for count, row in enumerate(rows, 1):
        if len(row) != 3:
            raise ValueError(f"Record {count} needs exactly three fields")
        key, revision, raw = row
        if not key or key.strip() != key or not key.isprintable():
            raise ValueError(f"Check identifier at record {count}")
        if not re.fullmatch(r"[0-9]+", revision):
            raise ValueError(f"Check revision at record {count}")
        rev = int(revision)
        if key not in latest or latest[key][0] < rev:
            latest[key] = (rev, {})
        if latest[key][0] == rev:
            latest[key][1].setdefault(raw, []).append(count)
    if not count:
        raise ValueError("No data records")
    resolved, review = {}, {}
    for key, (rev, values) in sorted(latest.items()):
        if locations is not None:
            locations[key] = sorted(n for rows in values.values() for n in rows)
        raw = next(iter(values))
        if len(values) == 1 and re.fullmatch(r"-?[0-9]+", raw):
            resolved[key] = (rev, int(raw))
        else:
            reason = "conflict" if len(values) > 1 else "blank" if not raw else "invalid"
            review[key] = dict(reason=reason, revision=rev, readings=values)
    subtotal = sum(v[1] for v in resolved.values())
    summary = dict(records=count, confirmed_ids=len(resolved), subtotal_cents=subtotal,
                   total_cents=None if review else subtotal, review=review)
    return summary, resolved


def check(source, export=None):
    source_rows, export_rows = {}, {}
    left, a = read(source, source_rows if export is not None else None)
    if export is None:
        return dict(source=left, confirmed=sorted(a))
    right, b = read(export, export_rows)
    left_ids = a.keys() | left["review"].keys()
    right_ids = b.keys() | right["review"].keys()
    changed = {k: dict(source=a[k], export=b[k])
               for k in sorted(a.keys() & b.keys()) if a[k] != b[k]}
    diff = dict(source_only=sorted(left_ids - right_ids), export_only=sorted(right_ids - left_ids),
                revision_or_amount_changed=changed)
    status = "review" if left["review"] or right["review"] or any(diff.values()) else "match"
    # A reviewed key can be present in both files but unresolved on one side.
    breaks = (left_ids ^ right_ids) | changed.keys() | left["review"].keys() | right["review"].keys()
    records = {k: {"source": source_rows.get(k, []), "export": export_rows.get(k, [])}
               for k in sorted(breaks)}
    return dict(source=left, export=right, **diff, status=status, break_records=records)


def demo(last_id):
    stream = io.StringIO()
    writer = csv.writer(stream)
    writer.writerow(HEADER)
    writer.writerows((f"R{i:03d}", 1, 1000) for i in range(1, 501))
    writer.writerow((last_id, 1, 3500))
    stream.seek(0)
    return stream


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--demo", action="store_true", help="Compare two built-in fictional lists")
    parser.add_argument("files", type=Path, nargs="*", metavar="CSV")
    args = parser.parse_args()
    try:
        if args.demo and not args.files:
            result = check(demo("007"), demo("7"))
        elif not args.demo and len(args.files) in (1, 2):
            streams = [io.StringIO(path.read_text(encoding="utf-8-sig"), newline="")
                       for path in args.files]
            result = check(*streams)
        else:
            parser.error("Use --demo or supply a source CSV and optionally an export CSV")
    except (ValueError, OSError, csv.Error) as exc:
        parser.error(str(exc))
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
