# How I validate investigations, record outcomes and learn from mistakes

A SOC portfolio should show more than a query returning rows. It should show **how the question was formed, how the data was checked, what was observed, what could be wrong, how the result was verified and what remains unknown**.

This guide describes the method I use across my Splunk and Wazuh labs. It is suitable for beginner L1 practice and can be adapted to other SIEM platforms.

## 1. Start with a question, not a tool

Write one investigation question before opening Splunk. Make it testable.

| Too broad | Better investigation question |
|---|---|
| Find hackers | Are repeated failed SSH authentications followed by a successful login from the same source and account? |
| Detect malware | Which process-creation events match the behaviour in this test, and what parent process and user launched them? |
| Check DNS attacks | Which clients and domains appear in this sample, what response codes are present, and is the observation window long enough to evaluate periodic activity? |
| Find data theft | Are unusually large outbound transfers present, and can the destination, user, process and business context be corroborated? |

Record the scope: environment, data sources, authorised test activity, time range, expected result and any exclusions.

## 2. Validate the data before trusting the detection

A search can be syntactically valid and still answer the wrong question. Check these items first:

1. **Index:** Does the selected index contain the data you meant to examine?
2. **Source and sourcetype:** Is the correct file/feed being searched, and is it parsed in the expected format?
3. **Time range:** Does the time picker include the event timestamps? Check UTC, local time and timezone offsets.
4. **Raw event:** Open the original event. Confirm what the source actually recorded.
5. **Field extraction:** Check that the field names in the SPL exist and contain the expected values. A field visible in `_raw` is not necessarily extracted as a searchable field.
6. **Completeness:** Compare event counts and time bounds with the dataset or test plan. Look for missing sources, duplicates and ingestion gaps.
7. **Context:** Confirm host, user, asset role, source/destination and approved activity where available.

Useful starter searches (replace the placeholders with your own index and field names):

### Inventory the data sources

```spl
index=<your_index> earliest=-24h latest=now
| stats count min(_time) AS first_seen max(_time) AS last_seen by source sourcetype host
| sort - count
```

### Inspect raw events and timestamps

```spl
index=<your_index> earliest=-24h latest=now
| table _time host source sourcetype _raw
| sort 0 _time
```

### Inspect the fields Splunk extracted

```spl
index=<your_index> earliest=-24h latest=now
| fieldsummary
```

Do not paste the example queries unchanged into a production search. Confirm the index, field names, permissions, search window and data volume first.

## 3. Build the evidence chain

Use this sequence for every investigation:

**Question → data source → validation → query → result → corroboration → assessment → next action.**

For each important claim, identify the record or screenshot that supports it. Keep direct observations separate from inferences.

| Evidence level | Example wording |
|---|---|
| Direct observation | “The Windows Security log contains Event ID 4625 for this account at this UTC time.” |
| Correlation | “A successful logon from the same host appears later in the selected time window.” |
| Inference | “The sequence may indicate password guessing followed by access; confirm with the account owner and endpoint context.” |
| Unknown | “The available logs do not show whether data was accessed after the logon.” |

A source IP, reputation result, ATT&CK mapping, supplied `event_type` value or high severity label is not proof of compromise on its own.

## 4. Test both positive and negative cases

A detection should be checked against at least two kinds of examples:

- **Positive test:** a controlled event that should match the stated detection condition.
- **Negative control:** benign or unrelated activity that should not match, or should be filtered out.

Where possible, also test edge cases: missing fields, duplicate events, alternate casing, different timestamp formats, multiple users behind NAT, and events just below or above a threshold.

Record the exact dataset, event IDs, time range, query version and expected result. Do not use a synthetic fixture as proof of production accuracy.

## 5. Choose an outcome that matches the evidence

Keep **detection-test result** separate from **incident disposition**. They answer different questions.

### Detection-test result

| Result | Meaning |
|---|---|
| **Passed — positive test** | The expected test event was ingested, parsed and matched by the detection. |
| **Passed — negative control** | The benign control did not trigger the detection, or was filtered as designed. |
| **Failed** | The required event was present and in scope, but the detection did not behave as specified. |
| **Inconclusive** | The data, fields, time range or test conditions were insufficient to judge the detection. |
| **Not tested** | No test was run. Do not describe this as passed. |

### Incident disposition

| Disposition | When to use it |
|---|---|
| **Benign / expected** | Evidence and authorised context support normal activity. Record why. |
| **Suspicious — escalate** | The evidence is concerning, but an analyst cannot yet confirm intent or impact. |
| **Confirmed incident** | Corroborated evidence meets the organisation's incident criteria. State what confirmed it. |
| **Inconclusive** | Evidence is missing, contradictory or too weak for a defensible conclusion. |
| **Pending verification** | A named system, account or business owner still needs to confirm context. |

For a lab, say “the test detection fired” or “the sample matched the query”. Do not say “the threat was contained” unless an authorised response was actually performed and verified.

## 6. Record mistakes as engineering evidence

A mistake is useful portfolio material when it is described precisely and followed by a reproducible correction. Do not hide it, blame the tool without evidence or invent a failure to make a project sound impressive.

Use this structure:

| Field | What to write |
|---|---|
| **Symptom** | What did you see? Include the exact error, unexpected count or missing field. |
| **Expected** | What should have happened, and why? |
| **Observed** | What actually happened? Include query, time range and relevant evidence. |
| **Root cause** | Which assumption was wrong: source, field, parser, timestamp, logic, configuration, permission or test fixture? |
| **Correction** | What exact change fixed it? |
| **Retest** | Which positive and negative cases were rerun? What changed? |
| **Residual limitation** | What is still not validated or supported? |
| **Prevention** | What check, test or documentation change prevents the same issue? |

### Examples from the portfolio and linked labs

These examples show why validation matters. They are limited to the documented datasets and test notes; they are not production incident claims.

1. **Suricata fixture field reuse:** the included regression notes describe an early generator that reused the sensor field for the appliance ID. Normalised sensor filtering then failed. The fixture was corrected to keep the appliance name in a separate field, and the test now checks the feed name on every record. See the [Splunk test notes](../projects/splunk-soc-lab/tests/README.md).
2. **Stale SSH and Apache source names:** the regression notes record dashboard views that referred to filenames absent from the bundled dataset directory. The verification test was changed to resolve JSON sources against the actual data directory. This is a repository-integrity issue, not proof that Splunk itself was faulty.
3. **DNS sample limitation:** my separate [DNS Splunk lab](https://github.com/praharshkumar23/SOC-DNS-Threat-Detection-Splunk) contains a 1,200-record sample in which all responses are `NOERROR`. That file cannot validate NXDOMAIN detection. The correct outcome is “not demonstrated by this sample”, not “NXDOMAIN detection passed”.
4. **SSH time-window limitation:** my separate [SSH Splunk lab](https://github.com/praharshkumar23/SSH-Log-Analysis-using-Splunk) has a 1,200-record sample whose timestamps span about 13.2 milliseconds. It can support field and query exercises, but it cannot validate a realistic ten-minute brute-force rate or a long-window alert schedule.
5. **Web dashboard dataset mismatch:** the [web dashboard project](https://github.com/praharshkumar23/Splunk-Dashboard-for-Web-Traffic-Logs) has a committed 2,000-record dataset made up of GET requests. Historical screenshots from an earlier build refer to additional mixed-access files that are not in that repository snapshot. The documentation distinguishes the screenshots from searches that can be reproduced with the currently committed file.
6. **Cross-source timestamp joins:** exact joins on timestamp strings are brittle when logs use different formats or timestamp precision. The [multi-source correlation lab](https://github.com/praharshkumar23/SOC-Multi-Source-Log-Correlation-Lab) uses bounded time-window review and raw-event inspection instead of assuming an exact timestamp or a universal `source_ip` field.

## 7. A concise outcome write-up

Use this format in a report, README or interview:

> **Question:** What did I try to determine?
>
> **Data and scope:** Which sample/feed, host, account and UTC time range did I use?
>
> **Validation:** How did I confirm ingestion, field extraction and timestamp quality?
>
> **Method:** Which SPL search or detection rule did I run, and what condition does it test?
>
> **Evidence:** Which records, result counts, timeline or screenshots support the result?
>
> **Outcome:** What was observed and what is the correct test result or disposition?
>
> **Mistake / correction:** What assumption or implementation failed, how was the cause found, and how was it retested?
>
> **Limitations:** What cannot be concluded from this dataset or environment?
>
> **Next action:** What log, owner confirmation, test or approval is still needed?

## 8. Evidence handling and safe publication

- Use isolated lab systems and authorised datasets. Never run attack simulations against systems you do not own or have permission to test.
- Use UTC in reports and preserve the original timezone information where possible.
- Redact usernames, public IPs, email addresses, tokens, API keys, internal hostnames, URLs and customer data before publishing screenshots or logs.
- Do not upload raw company logs or screenshots from an employer without explicit authorisation.
- Preserve original evidence separately from annotated copies. Record when a screenshot was captured and what query/time range it represents.
- Keep test data, live lab results and production observations clearly separated.

---

Maintained by **Praharsh Kumar** · [GitHub Profile](https://github.com/praharshkumar23).
