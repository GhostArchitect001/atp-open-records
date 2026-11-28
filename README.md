# atp-open-records
Open, tamper-evident batch records and a stand-alone verifier for smallholder supply chains. Early stage.
# ATP Open Records

Open, tamper-evident batch records and a stand-alone verifier for smallholder supply chains.

Status: early stage.** This repository is new. It holds the plan and the draft format. The reference verifier and the GPS boundary recorder are not published yet.

## The problem

Small farm cooperatives are asked to prove where their produce came from, for example to sell into the EU. Their records are usually on paper or in private databases that a buyer or auditor cannot check without trusting the seller.

## What this project will provide

1. An open record format** for a farm batch: where it was grown, the plot boundary, harvest details, and a history of every change.
2. Signed, tamper-evident entries**, so any later change to a record can be detected.
3. A small stand-alone verifier** that a buyer or auditor can run by themselves, without access to our platform.
4. An offline-friendly GPS boundary recorder** for basic phones, so an agent can walk the edge of a plot and record it, then submit when a signal is available.
5. Test data and a short guide** for cooperatives and agents.

Everything here is released under the Apache License 2.0.

## Why a separate open project

The format and the verifier are useful to anyone, not only to one platform. They come out of work on Africa Trust Protocol (ATP), a platform for farm batch records, but this repository contains only the open parts. It does not contain ATP's application code, credentials, or any real farmer data.

## Draft record (example with fake data)

```json
{
  "record_version": "0.1-draft",
  "batch_id": "EXAMPLE-0001",
  "harvest_date": "2026-10-01",
  "weight_kg": 120.5,
  "plot": {
    "boundary": [[7.4101, 7.6501], [7.4112, 7.6501], [7.4112, 7.6514], [7.4101, 7.6514]],
    "capture": "gps_walk",
    "typical_accuracy_m": 8
  },
  "history": [
    {"time": "2026-10-02T08:00:00Z", "change": "created", "by": "agent-01"}
  ],
  "integrity": {
    "hash": "to be defined",
    "signature": "to be defined"
  }
}
```

This is a draft to show the idea. Field names, the hashing method and the signature scheme are not final.

## Plan

| Stage | What | State |
| --- | --- | --- |
| 1 | Write the format specification and publish the examples | Planned |
| 2 | Signing and verification code | Planned |
| 3 | Stand-alone verifier with tests | Planned |
| 4 | Offline GPS boundary recorder | Planned |
| 5 | Pilot with a cooperative, then fix problems and write the guide | Planned |

## Privacy

Farm locations can identify people. Examples in this repository use invented data only. Real records must not be published here.

## Open questions

- Can the format reuse existing vocabularies, such as GS1 EPCIS or W3C Verifiable Credentials, instead of inventing new terms?
- How should signing keys be managed for non-technical users?
- What is the smallest record that is still useful to an auditor?

Ideas and feedback are welcome through issues.

## Licence

Apache License 2.0. See the LICENSE file.

## Contact

Harun Abdulkarim, Nigeria.
