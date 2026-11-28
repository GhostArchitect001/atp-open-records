"""Builds examples/example-record.json from invented data. Run from the repository root."""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "verifier"))
from verify_record import add_entry

rec = {
    "record_version": "0.1",
    "batch_id": "EXAMPLE-0001",
    "harvest_date": "2026-10-01",
    "weight_kg": 120.5,
    "plot": {
        "boundary": [[7.4101, 7.6501], [7.4112, 7.6501], [7.4112, 7.6514], [7.4101, 7.6514]],
        "capture": "gps_walk",
        "typical_accuracy_m": 8,
    },
}
add_entry(rec, "2026-10-02T08:00:00Z", "created", "agent-01")
add_entry(rec, "2026-10-03T09:30:00Z", "boundary_amended", "agent-01", {"reason": "re-walked after GPS drift"})
add_entry(rec, "2026-10-05T14:00:00Z", "checked", "reviewer-02", {"note": "reviewed by a second person"})
out = os.path.join(os.path.dirname(__file__), "example-record.json")
with open(out, "w", encoding="utf-8") as fh:
    json.dump(rec, fh, indent=2, ensure_ascii=False)
    fh.write("\n")
print("wrote", out)
