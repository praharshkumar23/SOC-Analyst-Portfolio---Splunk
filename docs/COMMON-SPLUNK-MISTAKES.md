# Common Splunk investigation mistakes and how to catch them

This is a practical troubleshooting sheet for home labs and L1 analysts. A query returning zero rows, an unexpected count or a dashboard that looks empty does not automatically mean the SIEM is broken. Verify the data path before changing the detection.

## Fast troubleshooting order

1. Confirm the selected time picker includes the event time.
2. Search the correct index and exact source file/feed.
3. Check the actual sourcetype and parsing mode.
4. Open raw events and inspect the field names.
5. Confirm timestamp extraction and timezone.
6. Remove one filter at a time to find where records disappear.
7. Compare the query with a known positive and a benign negative control.
8. Only then change the detection logic.

## Symptoms, likely causes and checks

| Symptom | Common cause | What to check |
|---|---|---|
| Search returns zero events | Wrong index, source, time range or host | Start broad; inspect `source`, `sourcetype`, `host`, `_time` and `_raw`. |
| Raw event contains a value but `field=value` finds nothing | Field extraction missing or field has a different name | Use `table _raw`, `fieldsummary` and the source's actual schema. Check case and punctuation. |
| Dashboard total differs from a guide screenshot | Different sample file, time picker, ingestion count or query filter | Record data filename, index, sourcetype and time range. Treat historical screenshots as evidence of that earlier run, not as the current dataset baseline. |
| Timechart shows one spike or no pattern | Test timestamps too close together, wrong timezone or unsuitable span | Check `min(_time)`, `max(_time)`, event count and timezone before interpreting frequency. |
| Brute-force count seems too high or too low | Event labels mixed with raw failures; a field counts attempts per event; username/source fragmentation | Separate event count from attempt count. Group by source and account; inspect raw sequence and semantics of each field. |
| Correlation search misses events | Different schemas, field names, NAT/proxy, timestamp precision or overly narrow window | Inspect each feed separately. Use stable IDs and bounded time windows; avoid exact timestamp-string joins. |
| Geo map is empty | Private/reserved IPs, missing GeoIP lookup or unavailable map feature lookup | Check whether the addresses are publicly geolocatable and whether the required lookup is installed. GeoIP is approximate context. |
| Alert fires on normal activity | Threshold too low, incomplete allowlist/context or broad rule condition | Review a baseline, add context carefully and test known-benign events. Do not suppress events solely by IP without understanding shared infrastructure. |
| Alert does not fire | Rule disabled, schedule/permissions issue, wrong time bounds or mismatched fields | Confirm the search works manually first; then inspect schedule, owner, permissions and job history. |
| Duplicate event counts | Re-ingestion, multiple copies, replay or duplicate source data | Check event IDs, source files, ingestion procedure and duplicate handling. |
| Search becomes slow | Broad time range, high-cardinality grouping, expensive regex or joining large event sets | Narrow the search, filter early, project only needed fields and test on a small time window. |
| Query works in one environment but not another | Different Splunk version, app, macros, lookups, index names or field extractions | Document prerequisites and validate the query against the destination schema. |

## Basic checks you can run

### 1. Confirm sources and volume

```spl
index=<your_index> earliest=-24h latest=now
| stats count min(_time) AS first_seen max(_time) AS last_seen by source sourcetype host
| sort - count
```

### 2. Inspect records before filtering

```spl
index=<your_index> earliest=-24h latest=now
| table _time host source sourcetype _raw
| sort 0 _time
```

### 3. Check extracted fields

```spl
index=<your_index> earliest=-24h latest=now
| fieldsummary
```

### 4. Add conditions one by one

Start with the broad event search. Add one filter, check the count, then add the next. This helps identify the exact condition that removes expected records.

### 5. Compare counts at each stage

```spl
index=<your_index> earliest=-24h latest=now
| stats count AS all_events
```

Then run the narrowed query and record both the original and filtered counts. Never compare counts from different time ranges or different dataset versions without saying so.

## Data semantics: count is not always attempt count

These values must not be confused:

- **Event count:** number of log records returned.
- **Attempt count:** attempts represented by a field such as `auth_attempts`, if its meaning is documented.
- **Distinct entities:** number of unique hosts, accounts, IPs or domains.
- **Detection count:** number of events or groups satisfying the detection rule.
- **Incident count:** number of cases opened; one incident can contain many alerts/events.

Document which one your panel displays. If a field is absent, null or duplicated, do not silently treat it as zero or one.

## Lessons from the portfolio's own test work

- A test fixture that reuses the same field for different concepts can break normalisation and cross-source filtering. Keep source, sensor, appliance and feed identity distinct, then assert each in validation.
- Stale filenames in dashboards make valid searches appear empty. Keep the data inventory and dashboard source names in sync.
- A very short sample time span cannot support a ten-minute threshold, long-window baseline or beaconing conclusion.
- A dataset with only successful DNS response codes cannot test NXDOMAIN detections.
- A large HTTP response or suspicious-looking path is an investigation lead, not proof of exfiltration or exploitation.

For detailed examples and outcome classifications, see [Investigation Outcomes and Mistake Log](INVESTIGATION-OUTCOMES-AND-MISTAKE-LOG.md). For the case write-up format, use the [SOC Investigation Note Template](CASE-NOTE-TEMPLATE.md).

---

Maintained by **Praharsh Kumar** · [GitHub Profile](https://github.com/praharshkumar23).
