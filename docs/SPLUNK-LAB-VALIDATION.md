# Splunk Lab Validation

This page records the offline checks run against the Splunk lab collection included in this portfolio.

## Inventory reviewed

- 21 Classic Simple XML dashboards.
- 19 synthetic JSON datasets containing 107,700 records.
- 166 dashboard panel searches.
- 33 packaged saved-search definitions; schedules are disabled in the package by default.
- 51 read-only threat-hunting queries.
- 7 incident reports with evidence indexes.
- 10 tabletop response playbooks.
- 3 CSV lookups, an installable Splunk app package, scripts and two offline test suites.

## Offline validation results

| Check | Result |
|---|---|
| `tests/verify_lab.py` | Passed: dashboard guide queries, saved-search configuration, and Windows/firewall fixtures checked |
| `tests/verify_v2.py` | Passed: dashboard XML, panel searches, app package, data mappings, evidence references and replay logic checked |
| App package | Matched the versioned source files; packaged schedules were disabled |
| Datasets | 19 JSON files and 107,700 records checked |
| Evidence and documentation | Incident indexes, playbooks, guides and local links checked |

## How to document an outcome or a failure

When a check passes, record the exact test, dataset, expected result and observed result. When it fails, record the symptom, root cause, correction and retest. Use **not tested** or **inconclusive** when evidence is missing; do not convert a pending live-lab check into a pass. The [Investigation Outcomes and Mistake Log](INVESTIGATION-OUTCOMES-AND-MISTAKE-LOG.md) defines the result labels and provides worked examples.

## What offline tests do not prove

These checks do not run SPL in a live Splunk search head. They do not verify live indexing, scheduled alert delivery, permissions, deployment compatibility or Splunk AppInspect certification. The included live-lab acceptance checklist should be completed in a dedicated training environment before enabling any schedules. Synthetic records are test fixtures, not evidence of real-world production detections.

---

Maintained by **Praharsh Kumar** · [GitHub Profile](https://github.com/praharshkumar23).
