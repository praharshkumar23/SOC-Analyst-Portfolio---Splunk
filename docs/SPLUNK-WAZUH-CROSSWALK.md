# Splunk and Wazuh — cross-SIEM investigation crosswalk

Splunk and Wazuh can support similar SOC tasks, but their configuration models, field names, rule engines and query languages are different. This page compares the workflow concepts; it is not a one-to-one syntax conversion guide.

| SOC task | Splunk in this portfolio | Wazuh in the companion portfolio |
|---|---|---|
| Collect telemetry | Upload lab data, Universal Forwarder, syslog or configured inputs | Wazuh agents, logcollector, Windows event collection, syslog and supported integrations |
| Parse and normalise | Sourcetype, timestamp extraction, field extraction, lookups and SPL `eval` | Decoders, pre-decoding, field extraction and Wazuh event fields |
| Write detections | SPL searches, saved searches, correlation and thresholds | Wazuh rules, rule levels, decoder conditions and custom XML rules |
| Search and investigate | Search & Reporting, SPL, time picker, dashboards | Wazuh Dashboard / Indexer search and event detail views |
| Visualise | Classic Simple XML dashboards and panels | Wazuh Dashboard visualisations and saved views |
| Map to ATT&CK | Detection catalogue and technique lookup | Wazuh rule metadata and investigation documentation |
| Manage the investigation | Evidence CSVs, reports, handoff notes and playbooks | Project investigation reports, screenshots, findings and response recommendations |
| Validate | Offline fixture checks plus live Splunk testing | Logtest, test events, rule verification and live event review |

## Important differences

- **SPL is not Wazuh rule syntax.** A `stats`, `timechart` or `lookup` SPL search cannot be pasted into `local_rules.xml`.
- **Wazuh rule IDs and Splunk saved-search names are different objects.** Keep the source rule, severity and event fields explicit in any cross-platform report.
- **Field names vary.** Windows Event IDs, Sysmon fields, Zeek fields and synthetic JSON fields may be normalised differently by each platform.
- **A matching event does not mean matching detection logic.** Recreate the hypothesis, thresholds, time window and exclusions, then test positive and negative examples separately.
- **Dashboards are not response actions.** A dashboard or alert does not automatically block an IP or isolate an endpoint unless a separately configured and authorised response integration exists.

## Suggested comparison exercise

Use the SSH authentication scenario:

1. Generate or ingest controlled failed and successful SSH authentication records.
2. In Splunk, verify timestamp parsing and fields, then group failed events by source and username.
3. In Wazuh, confirm the agent collected the authentication events and inspect the rule ID, decoded fields and alert details.
4. Compare what each platform exposes, which fields need normalisation and how false positives would be checked.
5. Document differences without claiming that the two platforms produce identical alerts.

For evidence, link to the [personal Splunk SSH project](https://github.com/praharshkumar23/SSH-Log-Analysis-using-Splunk) and the [Wazuh SSH investigation](https://github.com/praharshkumar23/SOC-Analyst-Portfolio---Wazuh/tree/main/01-ssh-bruteforce-detection).

---

Maintained by **Praharsh Kumar** · [GitHub Profile](https://github.com/praharshkumar23).
