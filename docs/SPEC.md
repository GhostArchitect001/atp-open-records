# ATP Open Records: format specification (draft 0.1)

Status: draft. Everything here may change.

## Purpose
A record for one farm batch whose history can be checked by anyone, without trusting the system that produced it.

## Record
A record is one JSON object.

| Field | Meaning |
| --- | --- |
| `record_version` | Always `"0.1"` in this draft |
| `batch_id` | Identifier chosen by the issuer |
| `harvest_date` | Date, `YYYY-MM-DD` |
| `weight_kg` | Number |
| `plot` | Plot details: `boundary` (list of `[lat, lng]` points), `capture` (how it was recorded), `typical_accuracy_m` |
| `history` | List of entries, oldest first |
| `head_hash` | The `hash` of the last history entry |

## History entry
| Field | Meaning |
| --- | --- |
| `seq` | 1 for the first entry, then 2, 3, ... |
| `time` | UTC time, ISO 8601, for example `2026-10-02T08:00:00Z` |
| `change` | What happened, for example `created`, `boundary_amended`, `checked` |
| `by` | Who made the change (an identifier, not a personal name) |
| `data` | Extra details, free-form object |
| `prev_hash` | `hash` of the previous entry; 64 zeros for the first |
| `hash` | SHA-256 of this entry (see below) |

## How `hash` is computed
1. Take the entry without its `hash` field.
2. Write it as JSON with keys sorted, no spaces, UTF-8.
3. Compute SHA-256 and write it as 64 lowercase hex characters.

## What the verifier checks
- Entries are numbered 1, 2, 3 in order.
- Each entry's `prev_hash` equals the previous entry's `hash`.
- Each `hash` matches the entry's content.
- Times do not go backwards.
- `head_hash` equals the last entry's `hash`.

## What this does and does not prove
- It shows the history was not changed or cut after the fact, as long as someone holds a trusted copy of `head_hash`.
- It does **not** prove the first facts were true (a wrong weight stays wrong), and someone who controls the whole record could rebuild a new chain. Version 0.2 is planned to add digital signatures and published head hashes to close this gap.

## Privacy
Do not publish real farm locations. Examples use invented data.

## Not in this repository
This repository holds only the open format, the verifier, tests and examples. It does not include any platform's application code, user data or credentials.
