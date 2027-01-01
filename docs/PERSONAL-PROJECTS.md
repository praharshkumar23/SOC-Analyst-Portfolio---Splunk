# My personal SOC and cybersecurity projects

This index links to my independently maintained SOC and cybersecurity repositories. The integrated Splunk lab collection is catalogued separately in [Project Catalogue](PROJECT-CATALOG.md).

## Splunk and SIEM projects

| Repository | Focus |
|---|---|
| [SSH Log Analysis using Splunk](https://github.com/praharshkumar23/SSH-Log-Analysis-using-Splunk) | SSH connection and authentication records, failed-login searches, dashboard panels and triage |
| [DNS Threat Detection with Splunk](https://github.com/praharshkumar23/SOC-DNS-Threat-Detection-Splunk) | Zeek-style DNS telemetry, queried domains, clients, query types, response codes and RTT |
| [SOC Multi-Source Log Correlation Lab](https://github.com/praharshkumar23/SOC-Multi-Source-Log-Correlation-Lab) | Apache, Linux authentication, UFW and application logs correlated into a timeline |
| [Splunk Dashboard for Web Traffic Logs](https://github.com/praharshkumar23/Splunk-Dashboard-for-Web-Traffic-Logs) | Apache access-log dashboard, HTTP status distribution, URIs and client IPs |
| [SSH-HTTP Log Analysis using Splunk](https://github.com/praharshkumar23/SSH-HTTP-Log-Analysis-using-Splunk) | HTTP-only Zeek-style sample with URI, User-Agent, response-code and transfer-size investigations |
| [AWS GuardDuty Log Analysis using Splunk](https://github.com/praharshkumar23/AWS-GuardDuty-Log-Analysis-using-Splunk) | GuardDuty-oriented findings and cloud threat investigation in Splunk |
| [SIEM Log Generator](https://github.com/praharshkumar23/SIEM-Log-Generator) | Synthetic security-event generation for parsing, ingestion and detection practice |
| [Multi-SIEM SOC Lab — 5 VM Environment](https://github.com/praharshkumar23/Multi-SIEM-SOC-Lab-5-VM-Environment-) | A multi-platform SOC home lab involving Splunk, Sentinel, Wazuh, Elastic and a Windows endpoint |

The sample sizes and dataset limitations are documented in the individual repositories. For example, the current personal DNS sample contains only `NOERROR` responses, the personal HTTP repository has no separate SSH dataset, and the personal Apache dashboard sample is GET-only. Use the repository-specific dataset notes rather than combining these datasets as if they were one collection.

## Wazuh portfolio

[**SOC Analyst Portfolio — Wazuh**](https://github.com/praharshkumar23/SOC-Analyst-Portfolio---Wazuh)

The Wazuh portfolio is intentionally separate from this Splunk edition. It contains 12 project folders: 11 home-lab investigations and a CloudLog offline log-triage project report. Its work covers Linux authentication, sudo, FIM, network monitoring, Suricata, Sysmon, phishing simulation, IOC hunting, Windows security events, forensics and Active Directory.

## SOC investigation and learning resources

| Repository | Purpose |
|---|---|
| [SOC Analyst Playbooks](https://github.com/praharshkumar23/soc-analyst-playbooks) | SOC L1 triage workflow, alert investigation playbooks, interview scenarios and templates |
| [SOC Analyst Roadmap 2026](https://github.com/praharshkumar23/Soc-analyst-roadmap-2026-) | Structured SOC learning path and practical project guides |
| [CloudLog](https://github.com/praharshkumar23/CloudLog) | Local-first, offline log triage and investigation application |
| [PhishTriage-Pro](https://github.com/praharshkumar23/PhishTriage-Pro) | Phishing analysis and triage application |
| [AI Phishing Scanner v3](https://github.com/praharshkumar23/AI-Phishing-Scanner-v3) | AI-assisted phishing analysis project |

## How these projects connect

A practical investigation can move between projects:

1. Use the SIEM Log Generator or a project dataset to create controlled test records.
2. Ingest and search the relevant telemetry with Splunk or Wazuh.
3. Use the SOC Playbooks to structure validation, evidence collection and escalation.
4. Use the Multi-Source Correlation Lab to practise building a timeline across different logs.
5. Use CloudLog for an offline first-pass review of supported log formats.
6. Use the AI Security Research work as a separate lens for assessing risks introduced by AI systems and tools.

These links are project references, not a claim that all repositories share one live technical integration.

---

Maintained by **Praharsh Kumar** · [GitHub Profile](https://github.com/praharshkumar23).
