#!/usr/bin/env python3
"""ATP Open Records: stand-alone verifier (draft v0.1).

Checks that a batch record's history has not been altered. It uses only the
Python standard library and needs no network access and no ATP software.

Usage:   python3 verify_record.py record.json
Exit code: 0 = record is consistent, 1 = problem found, 2 = file unreadable.
"""
import hashlib
import json
import sys

GENESIS = "0" * 64


def canonical(obj):
    """Stable text form of a JSON value, so the same data always hashes the same."""
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


def entry_hash(entry):
    body = {k: v for k, v in entry.items() if k != "hash"}
    return hashlib.sha256(canonical(body).encode("utf-8")).hexdigest()


def add_entry(record, time, change, by, data=None):
    """Append a history entry to a record and keep the chain valid (used to make examples)."""
    hist = record.setdefault("history", [])
    prev = hist[-1]["hash"] if hist else GENESIS
    entry = {"seq": len(hist) + 1, "time": time, "change": change, "by": by,
             "data": data or {}, "prev_hash": prev}
    entry["hash"] = entry_hash(entry)
    hist.append(entry)
    record["head_hash"] = entry["hash"]
    return record


def verify(record):
    """Returns a list of problems. An empty list means the record is consistent."""
    problems = []
    if not isinstance(record, dict):
        return ["record is not a JSON object"]
    if record.get("record_version") != "0.1":
        problems.append("unsupported record_version (expected 0.1)")
    hist = record.get("history")
    if not isinstance(hist, list) or not hist:
        return problems + ["history is missing or empty"]
    prev = GENESIS
    last_time = ""
    for i, e in enumerate(hist, start=1):
        if not isinstance(e, dict):
            problems.append("entry %d is not an object" % i)
            continue
        if e.get("seq") != i:
            problems.append("entry %d has wrong sequence number %r" % (i, e.get("seq")))
        if e.get("prev_hash") != prev:
            problems.append("entry %d does not follow the previous entry (chain broken)" % i)
        if e.get("hash") != entry_hash(e):
            problems.append("entry %d was changed after it was recorded (hash mismatch)" % i)
        t = str(e.get("time", ""))
        if t < last_time:
            problems.append("entry %d is dated earlier than the entry before it" % i)
        last_time = max(last_time, t)
        prev = e.get("hash", "")
    if record.get("head_hash") != prev:
        problems.append("head_hash does not match the last entry (entries removed or added)")
    return problems


def main(argv):
    if len(argv) != 2:
        print(__doc__)
        return 2
    try:
        with open(argv[1], encoding="utf-8") as fh:
            record = json.load(fh)
    except (OSError, ValueError) as exc:
        print("Cannot read record: %s" % exc)
        return 2
    problems = verify(record)
    if problems:
        print("NOT CONSISTENT:")
        for p in problems:
            print(" -", p)
        return 1
    print("OK: %d history entries, chain intact. head_hash=%s" % (len(record["history"]), record["head_hash"]))
    print("Note: this shows the history was not altered; it does not prove the original facts were true.")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
