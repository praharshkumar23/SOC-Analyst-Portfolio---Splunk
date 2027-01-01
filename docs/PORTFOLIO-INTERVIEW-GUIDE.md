# Explaining this portfolio in a SOC interview

The best walkthrough is specific and evidence-led. Choose one project that you personally implemented, explain the telemetry and query, then state what the evidence did and did not prove.

## Suggested 90-second introduction

> I have been building practical SOC skills through separate Splunk and Wazuh home-lab projects. My work focuses on log ingestion and validation, alert triage, SPL searches, Wazuh rules, event correlation, endpoint and network telemetry, and documenting investigation findings. I also maintain CloudLog, an offline-first log triage application, and have completed separate AI security research. I keep the sample datasets and lab results clearly scoped, so I can explain what was tested locally and what has not been validated in production.

Adjust this to your real experience and only keep statements you can explain in detail.

## Choose a project and explain it in this order

1. **Objective:** What security question were you trying to answer?
2. **Environment:** Which product, endpoint, data source and lab network did you use?
3. **Telemetry:** Which events and fields mattered? How did you check ingestion and timestamp parsing?
4. **Detection:** What SPL search or Wazuh rule did you create or use? What does each important clause do?
5. **Evidence:** Which result, event detail, screenshot, timeline or report supports the conclusion?
6. **False positives:** What benign activity could look similar? What negative test did you perform?
7. **Limitations:** What is missing from the dataset or environment? Was the result validated in a live product?
8. **Next step:** What additional log, enrichment, threshold test or escalation would improve the investigation?

## Strong topics to practise

- SSH failures followed by a successful logon.
- Windows account and privileged-group changes.
- PowerShell and Sysmon process telemetry.
- DNS query volume and response codes.
- HTTP 4xx/5xx responses, suspicious paths and scripted User-Agent strings.
- Cross-source timelines using authentication, firewall, web and application logs.
- Cloud audit events and GuardDuty sample findings.
- Wazuh custom rules, decoders and Logtest.
- AI application risks such as prompt injection and unsafe tool use.

## Be precise when describing project work

- Your own Splunk repositories and Wazuh portfolio are separate pieces of personal project work.
- The portfolio includes a 21-dashboard Splunk SOC lab collection that I maintain as part of this portfolio. I can explain its dashboards, SPL searches, datasets, reports, playbooks, validation process and the changes made for this portfolio edition. The written permission covering the incorporated lab content is recorded in `LICENSE.md`.
- Offline unit/fixture tests do not prove that a search runs correctly in a live Splunk environment.
- Synthetic sample events do not prove that a real attacker or production incident was observed.
- If an exercise did not test a response action, do not say the threat was contained.

## How to explain an outcome or a mistake

Use a short evidence-led structure:

1. **Expected:** What did you think should happen?
2. **Observed:** What did the logs or tests actually show?
3. **Gap:** What did not match, or what could not be proven?
4. **Cause:** How did you isolate the root cause?
5. **Fix:** What did you change?
6. **Retest:** Which positive and negative controls did you rerun?
7. **Residual risk:** What remains untested?

Example: “My first search returned no SSH events. I did not immediately change the detection threshold. I checked the time picker, index, source filename and extracted fields. The dashboard used an old source filename that was not in the bundled data directory. I corrected the source reference, reran the search and checked that the expected records were returned. I documented the mismatch and added a repository validation check so the issue would be caught earlier.”

Only use this example when it accurately matches the work you performed and can be supported by the test notes. The integrated lab's regression notes document stale SSH and Apache filenames; the portfolio's [outcome and mistake-log guide](INVESTIGATION-OUTCOMES-AND-MISTAKE-LOG.md) explains the evidence standard.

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
