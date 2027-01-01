# SOC analyst workflow — evidence before conclusion

This workflow is an original portfolio addition. It is intended to be used alongside the Splunk exercises, the Wazuh investigations and the SOC Analyst Playbooks repository.

## 1. Alert intake

Capture the detection name, source platform, alert time, rule ID, severity, host, user, source and destination context, and the reason the alert fired.

Do not assume that a high severity label proves the event is malicious. Severity is a prioritisation aid.

## 2. Validate the telemetry

Before interpreting the event, check:

- Is the expected log source connected and sending events?
- Is the selected index or data view correct?
- Does the source format match the configured sourcetype or decoder?
- Are timestamps parsed correctly and in the expected timezone?
- Are the key fields populated, or are they only visible in raw event text?
- Is the event duplicated or repeated by ingestion?

A query returning no results can indicate a wrong field, source, time range or ingestion problem. It does not automatically prove the activity did not occur.

## 3. Establish context

Review the user, host, asset role, privilege level, normal working pattern and recent authorised changes. Consider VPNs, proxies, NAT, shared jump hosts, service accounts and maintenance windows.

An IP address may represent a gateway or shared egress point. Do not identify a person or attacker from an IP alone.

## 4. Correlate related events

Use stable identifiers where possible:

- Hostname or asset ID.
- Account or user ID.
- Logon/session ID.
- Process ID and parent process.
- Message, object or event ID.
- Source/destination address plus time window.

Build a timeline in UTC. When sources use different timestamp precision or formats, use a bounded time window and corroborating fields rather than joining on an exact timestamp string.

## 5. Test both explanations

Record evidence that supports suspicious activity and evidence that could support a benign explanation. Useful negative controls include known-good logons, approved administration, expected scanners, normal application errors and legitimate large transfers.

Do not treat an IOC match, a supplied `event_type` label or an ATT&CK mapping as independent proof of compromise.

## 6. Assess and communicate

State:

- What the telemetry directly shows.
- What is inferred from correlation.
- What remains unknown.
- Potential impact and affected scope.
- Confidence level and why.
- What additional evidence would change the assessment.

Use the organisation's severity model. Thresholds in synthetic labs are examples, not universal SOC standards.

## 7. Escalate and recommend action

Follow the approved incident-response process. An L1 analyst should not isolate a system, disable an account, block an address or delete data unless that action is explicitly within their authority and procedure.

For real incidents, preserve evidence and route containment decisions to the authorised owner.

## 8. Write the investigation record

Every case should record:

| Field | What to capture |
|---|---|
| Alert | Rule name, ID, severity and alert reason |
| Scope | Hosts, accounts, IPs, time range and data sources |
| Evidence | Event IDs, raw event references, queries and screenshots |
| Timeline | UTC time, event, source and confidence |
| Analysis | Supporting evidence and benign alternatives |
| Disposition | Benign, suspicious, confirmed incident or inconclusive — with rationale |
| Limitations | Missing logs, parsing gaps, sample limitations and uncertainty |
| Next action | Escalation owner, recommended check and approval boundary |

Use the [SOC Analyst Playbooks repository](https://github.com/praharshkumar23/soc-analyst-playbooks) for reusable L1 investigation templates.

---

Maintained by **Praharsh Kumar** · [GitHub Profile](https://github.com/praharshkumar23).
