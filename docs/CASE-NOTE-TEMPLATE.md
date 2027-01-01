# SOC investigation note template

Copy this template for a new case. Replace the placeholders and remove sections that do not apply. Do not fill gaps with assumptions.

---

# Case [CASE-ID] — [short, factual title]

| Field | Value |
|---|---|
| Status | New / In progress / Pending verification / Closed |
| Priority | [organisation's severity/priority] |
| Analyst | [name or lab identifier] |
| Environment | Lab / Production (only if authorised and true) |
| Detection | [rule name and ID] |
| Platform | [Splunk / Wazuh / other] |
| First observed (UTC) | [timestamp] |
| Last observed (UTC) | [timestamp] |

## 1. Executive summary

[Two to four sentences. State what was observed, why it matters and the current disposition. Do not claim compromise or containment without supporting evidence.]

## 2. Investigation question and scope

- **Question:** [What are you trying to establish?]
- **Systems / accounts:** [Host, user, asset or service]
- **Data sources:** [Index, sourcetype, log file, sensor]
- **Time range:** [Start/end in UTC; explain any time offset]
- **Authorisation / test context:** [Why the activity was in scope]
- **Out of scope:** [What was not examined]

## 3. Data validation

| Check | Result | Evidence / note |
|---|---|---|
| Correct index and source | Pass / Fail / Unknown | |
| Correct sourcetype / parser | Pass / Fail / Unknown | |
| Timestamp and timezone | Pass / Fail / Unknown | |
| Required fields extracted | Pass / Fail / Unknown | |
| Event count and time bounds | Pass / Fail / Unknown | |
| Duplicate or missing data reviewed | Pass / Fail / Unknown | |

## 4. Queries and method

Record the exact SPL or detection logic, the time picker range and any values substituted for placeholders.

```spl
[Paste the exact query used]
```

**What the query tests:** [Explain the filter, aggregation, sequence or threshold in plain language.]

**Expected result:** [What should match if the hypothesis is correct?]

## 5. Evidence and timeline

| Time (UTC) | Source | Event / record ID | Observation | Evidence reference |
|---|---|---|---|---|
| | | | | |

Keep direct observations separate from interpretation. Link redacted screenshots, CSV evidence indexes or raw event references where available.

## 6. Correlation and alternatives

**Supporting evidence**
- [Evidence supporting the alert or hypothesis]

**Contradictory / benign evidence**
- [Approved activity, known-good control, parser issue, NAT/VPN context, expected application behaviour]

**Additional confirmation needed**
- [Owner confirmation, second log source, endpoint details, cloud audit record]

## 7. Test result and case disposition

- **Detection-test result:** Passed positive / Passed negative control / Failed / Inconclusive / Not tested.
- **Case disposition:** Benign / Suspicious — escalate / Confirmed incident / Inconclusive / Pending verification.
- **Reason:** [Explain which evidence supports the selection.]
- **Confidence:** Low / Medium / High, with a brief reason. Confidence is not a substitute for evidence.

## 8. Mistake, troubleshooting and correction log

| Symptom | Root cause | Correction | Retest result |
|---|---|---|---|
| [What failed or looked wrong] | [Evidence-backed cause] | [Change made] | [Positive/negative retest] |

If no issue occurred, write “No implementation error observed during this test” rather than inventing one. You can still record limitations or untested assumptions.

## 9. Impact and recommended next action

- **Potential impact:** [What could be affected; do not overstate]
- **Immediate action taken:** [Only actions actually performed]
- **Recommended action:** [What should happen next]
- **Approval / owner:** [Who is authorised to approve it]
- **Escalation:** [Who needs to receive the handoff]

## 10. Limitations and closure

- [Missing telemetry, synthetic data, short time range, unsupported parsing, untested alert schedule, no production validation]
- [What the evidence does not prove]
- [What would be required to close the remaining gap]

**Final outcome:** [One concise evidence-based statement.]

---

## Quick handoff summary

**Alert:** [name / ID]  
**Asset / account:** [value]  
**UTC window:** [start–end]  
**What I found:** [one or two lines]  
**What I checked:** [data sources / queries]  
**What remains unknown:** [gap]  
**Recommended next step:** [action and owner]  
**Evidence:** [report / query / screenshot link]
