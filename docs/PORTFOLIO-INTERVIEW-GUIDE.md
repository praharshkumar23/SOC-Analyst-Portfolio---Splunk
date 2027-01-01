# Explaining my SOC Analyst portfolio in an interview

The best walkthrough is specific and evidence-led. Choose an investigation you can explain, describe the telemetry and query, then state what the evidence did and did not prove.

## Suggested 90-second introduction

> I have been building a practical SOC Analyst portfolio across Splunk and Wazuh, with supporting projects in threat hunting, incident response, cloud monitoring, phishing analysis, log tooling and AI security. I work on log ingestion and validation, SPL searches, Wazuh rules, event correlation, endpoint and network telemetry, and documenting investigation findings. I also maintain CloudLog, an offline-first log triage application, and have completed research into ten AI attack vectors. I keep test data and lab results clearly scoped, so I can explain what was validated locally and what has not been tested in production.

Adjust this to your real experience and only keep statements you can explain in detail.

## Choose an investigation and explain it in this order

1. **Objective:** What security question were you trying to answer?
2. **Environment:** Which product, endpoint, data source and lab network did you use?
3. **Telemetry:** Which events and fields mattered? How did you check ingestion and timestamp parsing?
4. **Detection:** What SPL search or Wazuh rule did you create or use? What does each important clause do?
5. **Evidence:** Which result, event detail, screenshot, timeline or report supports the conclusion?
6. **False positives:** What benign activity could look similar? What negative test did you perform?
7. **Limitations:** What is missing from the dataset or environment? Was the result validated in a live product?
8. **Next step:** What additional log, enrichment, threshold test or escalation would improve the investigation?

## Topics across the portfolio

- SSH failures followed by a successful logon.
- Windows account and privileged-group changes.
- PowerShell and Sysmon process telemetry.
- DNS query volume and response codes.
- HTTP 4xx/5xx responses, suspicious paths and scripted User-Agent strings.
- Cross-source timelines using authentication, firewall, web and application logs.
- Cloud audit events and GuardDuty sample findings.
- Wazuh custom rules, decoders and Logtest.
- Phishing analysis, email evidence and URL triage.
- AI application risks such as prompt injection and unsafe tool use.

## How to explain the portfolio structure

My SOC work is presented as one portfolio. The GitHub repositories are organised by platform and project area so that dashboards, datasets, screenshots and configuration files stay easy to navigate. Splunk and Wazuh are not competing portfolios; they are two SIEM implementations of related investigation skills. The same evidence-first workflow connects them.

The [SOC project ecosystem index](PERSONAL-PROJECTS.md) connects the Splunk labs, Wazuh investigations, CloudLog, SOC playbooks, roadmap, phishing tools and AI security research.

## Explain outcomes accurately

- A passing offline fixture test does not prove that a search runs correctly in a live Splunk environment.
- Synthetic sample events do not prove that a real attacker or production incident was observed.
- A supplied event_type label, IOC match, ATT&CK mapping or severity value is a lead or metadata; validate the raw evidence.
- If an exercise did not test a response action, do not say the threat was contained.
- Separate the detection-test result from the incident disposition. A search can pass its positive test while the case remains suspicious or inconclusive.

## How to explain a mistake

Use a short evidence-led structure:

1. **Expected:** What did you think should happen?
2. **Observed:** What did the logs or tests actually show?
3. **Gap:** What did not match, or what could not be proven?
4. **Cause:** How did you isolate the root cause?
5. **Fix:** What did you change?
6. **Retest:** Which positive and negative controls did you rerun?
7. **Residual risk:** What remains untested?

Example: “My first search returned no SSH events. I did not immediately change the detection threshold. I checked the time picker, index, source filename and extracted fields. The dashboard used an old source filename that was not in the bundled data directory. I corrected the source reference, reran the search and checked that the expected records were returned. I documented the mismatch and added a repository validation check so the issue would be caught earlier.”

The integrated lab's regression notes document stale SSH and Apache filenames; the [outcome and mistake-log guide](INVESTIGATION-OUTCOMES-AND-MISTAKE-LOG.md) explains the evidence standard.

Never invent a mistake for an interview. “No implementation error observed during this test” is a valid result. A real limitation—such as missing telemetry, a short sample window or an untested live alert schedule—is worth explaining clearly.

## Questions to prepare for

- Why did you choose this index, sourcetype and time range?
- How did you prove the field was extracted correctly?
- What does the detection rule actually match?
- What would make this a false positive?
- How would you correlate the alert with a second log source?
- What evidence would you preserve before containment?
- What would you ask a senior analyst or system owner before taking action?
- What has not been tested in your lab?

---

Maintained by **Praharsh Kumar** · [GitHub Profile](https://github.com/praharshkumar23).
