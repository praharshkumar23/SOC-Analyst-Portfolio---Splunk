# SOC Project Ecosystem

This index is the navigation map for my SOC Analyst portfolio. The projects are organised into focused GitHub repositories by platform or topic so that each one can keep its own datasets, screenshots, configuration and investigation notes. **They are not separate portfolios or unrelated workstreams — they are connected parts of one SOC learning and engineering portfolio.**

## Splunk and SIEM investigations

| Project | Focus |
|---|---|
| [SSH Log Analysis using Splunk](https://github.com/praharshkumar23/SSH-Log-Analysis-using-Splunk) | SSH connection and authentication records, failed-login searches, dashboard panels and triage |
| [DNS Threat Detection with Splunk](https://github.com/praharshkumar23/SOC-DNS-Threat-Detection-Splunk) | Zeek-style DNS telemetry, queried domains, clients, query types, response codes and RTT |
| [SOC Multi-Source Log Correlation Lab](https://github.com/praharshkumar23/SOC-Multi-Source-Log-Correlation-Lab) | Apache, Linux authentication, UFW and application logs correlated into a timeline |
| [Splunk Dashboard for Web Traffic Logs](https://github.com/praharshkumar23/Splunk-Dashboard-for-Web-Traffic-Logs) | Apache access-log dashboard, HTTP status distribution, URIs and client IPs |
| [SSH-HTTP Log Analysis using Splunk](https://github.com/praharshkumar23/SSH-HTTP-Log-Analysis-using-Splunk) | HTTP-only Zeek-style sample with URI, User-Agent, response-code and transfer-size investigations |
| [AWS GuardDuty Log Analysis using Splunk](https://github.com/praharshkumar23/AWS-GuardDuty-Log-Analysis-using-Splunk) | GuardDuty-oriented findings and cloud threat investigation in Splunk |
| [SIEM Log Generator](https://github.com/praharshkumar23/SIEM-Log-Generator) | Synthetic security-event generation for parsing, ingestion and detection practice |
| [Multi-SIEM SOC Lab — 5 VM Environment](https://github.com/praharshkumar23/Multi-SIEM-SOC-Lab-5-VM-Environment-) | Multi-platform SOC home lab involving Splunk, Sentinel, Wazuh, Elastic and a Windows endpoint |

The datasets in these repositories represent different lab exercises and must be interpreted separately. For example, the current DNS sample contains only `NOERROR` responses, the HTTP repository has no separate SSH dataset, and the Apache dashboard sample is GET-only. These are useful investigation constraints, not reasons to combine the files into one synthetic incident.

## Wazuh investigations and endpoint monitoring

[**SOC Analyst Portfolio — Wazuh**](https://github.com/praharshkumar23/SOC-Analyst-Portfolio---Wazuh)

The Wazuh project collection contains 12 project areas: 11 home-lab investigations and CloudLog offline log-triage documentation. It covers Linux authentication, sudo, file integrity monitoring, network security, Suricata, Sysmon, phishing simulation, IOC hunting, Windows security events, incident forensics and Active Directory.

The Splunk and Wazuh repositories are organised by platform for practical navigation. The investigation workflow, evidence standards and portfolio identity are unified. See the [Splunk–Wazuh crosswalk](SPLUNK-WAZUH-CROSSWALK.md) for a technical comparison of collection, parsing, detection, search, visualisation and validation.

## Tools, playbooks and learning resources

| Project | Purpose |
|---|---|
| [SOC Analyst Playbooks](https://github.com/praharshkumar23/soc-analyst-playbooks) | SOC L1 triage workflow, alert investigation playbooks, interview scenarios and templates |
| [SOC Analyst Roadmap 2026](https://github.com/praharshkumar23/Soc-analyst-roadmap-2026-) | Structured SOC learning path and practical project guides |
| [CloudLog](https://github.com/praharshkumar23/CloudLog) | Local-first, offline log triage and investigation application |
| [PhishTriage-Pro](https://github.com/praharshkumar23/PhishTriage-Pro) | Phishing analysis and triage application |
| [AI Phishing Scanner v3](https://github.com/praharshkumar23/AI-Phishing-Scanner-v3) | AI-assisted phishing analysis project |

## How the portfolio projects work together

A practical investigation can move through the project ecosystem:

1. Use the SIEM Log Generator or a focused project dataset to create controlled test records.
2. Ingest and search relevant telemetry with Splunk or Wazuh.
3. Use the SOC Playbooks to structure validation, evidence collection and escalation.
4. Use the Multi-Source Correlation Lab to practise timeline reconstruction across different logs.
5. Use CloudLog for an offline first-pass review of supported log formats.
6. Apply the AI Security Research findings when evaluating risks introduced by AI-enabled applications and tools.
7. Record expected versus observed results, mistakes, corrections and remaining limitations using the templates in this portfolio.

The repositories are separate technical workspaces connected by a common portfolio, investigation process and documentation standard. A link between projects does not imply that they share one live data pipeline or runtime integration.

---

Maintained by **Praharsh Kumar** · [GitHub Profile](https://github.com/praharshkumar23).
