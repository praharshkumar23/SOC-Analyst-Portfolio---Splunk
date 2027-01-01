<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=0:0F172A,50:1D4ED8,100:0EA5E9&height=170&section=header&text=SOC%20Analyst%20Portfolio&fontSize=36&fontColor=ffffff&animation=fadeIn&fontAlignY=36&desc=Splunk%20SIEM%20%7C%20Threat%20Detection%20%7C%20Incident%20Investigation&descAlignY=60&descSize=14" width="100%" alt="SOC Analyst Portfolio banner" />

<img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=20&duration=3200&pause=900&color=38BDF8&center=true&vCenter=true&width=850&lines=Splunk+SIEM+%7C+SPL+Investigation;Detection+Engineering+%7C+Threat+Hunting;Incident+Response+%7C+Evidence+Review;Wazuh+%7C+Cloud+Security+%7C+AI+Security" alt="Animated SOC focus" />

**Praharsh Kumar**  
SOC Analyst | SIEM Investigations | Detection & Incident Response

[GitHub Profile](https://github.com/praharshkumar23) · [Splunk projects](docs/PERSONAL-PROJECTS.md) · [Separate Wazuh portfolio](https://github.com/praharshkumar23/SOC-Analyst-Portfolio---Wazuh)

</div>

---

## About this portfolio

This is the **Splunk-first edition** of my SOC Analyst portfolio. It brings together my own Splunk labs, log-analysis projects, SIEM tooling and investigation work, while keeping my Wazuh portfolio as a separate companion repository.

The portfolio brings together my Splunk and Wazuh investigations, security tooling, research and an integrated Splunk SOC lab collection with dashboards, datasets, hunt queries, investigation reports, response playbooks and an installable app. The incorporated Splunk lab content is included with written permission; the permission record is kept in [LICENSE.md](LICENSE.md). My independently maintained repositories are linked separately so their project histories, evidence and implementation details remain easy to review.

The emphasis is on work that can be examined and explained: log sources, ingestion, SPL searches, detections, dashboards, evidence, analyst decisions, limitations and troubleshooting.

## Portfolio at a glance

| Area | Included material |
|---|---|
| Splunk lab suite | 21 dashboard definitions, 166 panel searches, 33 packaged alert searches |
| Investigation material | 7 incident reports with evidence indexes |
| Threat hunting | 51 read-only SPL hunt queries |
| Response guidance | 10 tabletop response playbooks |
| Sample data | 19 synthetic datasets, 107,700 records |
| Detection mapping | 27 feed-specific rules mapped to 18 ATT&CK technique or sub-technique IDs, plus a cross-source risk analytic |
| Personal Splunk work | 8 separately maintained Splunk / SIEM repositories |
| Wazuh work | 12-project companion portfolio: 11 investigations and CloudLog documentation |
| Additional work | CloudLog, SOC playbooks, SOC roadmap and AI security research |

<sub>Counts above describe the integrated Splunk lab suite and linked portfolio material. They do not represent live production telemetry or validated real-world detection performance.</sub>

## Start here

| Start point | What it contains |
|---|---|
| [Project catalogue](docs/PROJECT-CATALOG.md) | All 21 dashboard areas, reports, hunts and playbooks in the included Splunk lab |
| [My personal projects](docs/PERSONAL-PROJECTS.md) | My own Splunk repositories, Wazuh portfolio, CloudLog and related work |
| [Analyst workflow](docs/ANALYST-WORKFLOW.md) | A repeatable alert-triage and investigation process |
| [Investigation outcomes and mistake log](docs/INVESTIGATION-OUTCOMES-AND-MISTAKE-LOG.md) | How I validate results, classify outcomes, find root causes and document lessons |
| [SOC investigation note template](docs/CASE-NOTE-TEMPLATE.md) | A reusable case report and shift-handoff format |
| [Common Splunk mistakes](docs/COMMON-SPLUNK-MISTAKES.md) | Troubleshooting checklist for fields, indexes, time ranges, counts and detections |
| [Splunk ↔ Wazuh crosswalk](docs/SPLUNK-WAZUH-CROSSWALK.md) | How the same SOC workflow is implemented across both SIEM platforms |
| [Interview walkthrough](docs/PORTFOLIO-INTERVIEW-GUIDE.md) | How to explain the work accurately and defend the technical decisions |
| [AI Security Research](docs/AI-SECURITY-RESEARCH.md) | Summary of my separate research into ten AI attack vectors |
| [Splunk lab validation](docs/SPLUNK-LAB-VALIDATION.md) | Offline test results, coverage and deployment limitations |
| [Create the GitHub repository](docs/CREATE-GITHUB-REPOSITORY.md) | Steps to publish this bundle as a new repository |

## Featured Splunk SOC lab

<details open>
<summary><strong>Splunk SOC Analyst Lab 2.0 — 21 dashboards and investigation suite</strong></summary>

This Splunk lab suite is integrated into my portfolio under `projects/splunk-soc-lab/`. It includes the guides, sample data, dashboard XML, screenshots, saved searches, scripts, app package, reports, playbooks and tests. 

<p align="center">
  <img src="projects/splunk-soc-lab/screenshots/executive-dashboard.png" width="900" alt="SOC executive dashboard preview" />
</p>

| Capability | What is included |
|---|---|
| Dashboards | 21 Classic Simple XML dashboard definitions, with 166 panel searches |
| Detection rules | 5 foundation alert searches and 28 additional searches; the packaged app disables schedules by default |
| Threat hunting | 51 SPL hunt queries across endpoint, identity, email, cloud, network and data-loss telemetry |
| Incident investigations | 7 reports with CSV evidence indexes |
| Response playbooks | 10 tabletop playbooks; the app does not perform response actions |
| ATT&CK | 27 single-feed rules mapped to 18 technique or sub-technique IDs |
| Lookups | Asset, IOC and detection-coverage CSV files |
| App package | `splunk-app/soc_analyst_lab-2.0.0.spl` |
| Validation | Two offline Python test suites and a GitHub Actions workflow |

**Useful entry points**

- [Splunk lab overview](projects/splunk-soc-lab/README.md)
- [Data ingestion and replay](projects/splunk-soc-lab/data/README.md)
- [Dashboard and alert catalogue](docs/PROJECT-CATALOG.md)
- [Detection rules and SPL](projects/splunk-soc-lab/detections/README.md)
- [Threat-hunting library](projects/splunk-soc-lab/threat-hunting/README.md)
- [Incident report index](projects/splunk-soc-lab/incident-reports/README.md)
- [Response playbooks](projects/splunk-soc-lab/playbooks/README.md)
- [Splunk app installation](projects/splunk-soc-lab/splunk-app/README.md)
- [Offline verification plan](projects/splunk-soc-lab/tests/README.md)

**Important scope:** The sample records are synthetic. The offline tests check data fixtures, XML, saved-search configuration, package contents, evidence references and replay logic. They do not execute SPL in a running Splunk search head or verify live indexing, scheduled alert delivery, permissions or Splunk AppInspect certification. The lab test plan marks live Splunk acceptance as pending.

</details>

## My own Splunk and SIEM projects

These are my separately maintained repositories. They remain in their own repositories, so their individual READMEs, datasets, evidence and history remain available at their original locations.

| Project | Focus |
|---|---|
| [SSH Log Analysis using Splunk](https://github.com/praharshkumar23/SSH-Log-Analysis-using-Splunk) | SSH authentication records, failed-login analysis, SPL panels and triage context |
| [DNS Threat Detection with Splunk](https://github.com/praharshkumar23/SOC-DNS-Threat-Detection-Splunk) | Zeek-style DNS fields, query distribution, client activity and response-code analysis |
| [Multi-Source Log Correlation Lab](https://github.com/praharshkumar23/SOC-Multi-Source-Log-Correlation-Lab) | Apache, Linux authentication, UFW and application-log timeline review |
| [Splunk Web Traffic Dashboard](https://github.com/praharshkumar23/Splunk-Dashboard-for-Web-Traffic-Logs) | Apache access-log dashboards and HTTP response analysis |
| [HTTP Log Analysis with Splunk](https://github.com/praharshkumar23/SSH-HTTP-Log-Analysis-using-Splunk) | Zeek-style HTTP request, status-code, URI and User-Agent investigation |
| [AWS GuardDuty Log Analysis using Splunk](https://github.com/praharshkumar23/AWS-GuardDuty-Log-Analysis-using-Splunk) | GuardDuty finding review and Splunk-based cloud-security analysis |
| [SIEM Log Generator](https://github.com/praharshkumar23/SIEM-Log-Generator) | Synthetic event generation for SIEM ingestion and search practice |
| [Multi-SIEM SOC Lab — 5 VM Environment](https://github.com/praharshkumar23/Multi-SIEM-SOC-Lab-5-VM-Environment-) | Multi-platform SIEM setup and controlled SOC lab architecture |

See the full [personal project index](docs/PERSONAL-PROJECTS.md) for additional tooling and cross-project relationships.

## Wazuh portfolio — separate companion repository

My Wazuh-focused portfolio remains separate:

**[SOC Analyst Portfolio — Wazuh](https://github.com/praharshkumar23/SOC-Analyst-Portfolio---Wazuh)**

It contains 12 documented projects: 11 home-lab SOC investigations and the CloudLog offline log-triage project documentation. The work covers SSH brute-force detection, privileged activity, file integrity monitoring, Suricata, Windows Sysmon, phishing simulation, IOC hunting, Windows security monitoring, incident forensics and Active Directory security monitoring.

Keeping Splunk and Wazuh in separate repositories makes each platform's configurations, screenshots and evidence easier to review. The crosswalk in this portfolio explains how their investigation workflows relate without pretending their rules or schemas are interchangeable.

## Additional work and research

- **[CloudLog](https://github.com/praharshkumar23/CloudLog)** — my local-first log triage application for parsing, normalising, correlating and reviewing security events offline.
- **[SOC Analyst Playbooks](https://github.com/praharshkumar23/soc-analyst-playbooks)** — investigation workflows, L1 playbooks, interview practice and reusable triage templates.
- **[SOC Analyst Roadmap 2026](https://github.com/praharshkumar23/Soc-analyst-roadmap-2026-)** — structured learning guides and project exercises.
- **[PhishTriage-Pro](https://github.com/praharshkumar23/PhishTriage-Pro)** — phishing-analysis and triage tooling.
- **AI Security Research** — my separate research paper covering ten AI attack vectors, including jailbreaks, prompt injection, indirect prompt injection, Markdown exfiltration, SSRF via AI browsing, RAG poisoning, sandbox boundary testing, multimodal injection, insecure tool use and training-data extraction. [Research overview](docs/AI-SECURITY-RESEARCH.md).

## How I approach an investigation

1. Understand why the alert fired and which data source produced it.
2. Validate time range, timestamp parsing, host, account and extracted fields.
3. Check whether the signal is supported by raw events and other telemetry.
4. Build a timeline and correlate only where the identifiers and time context support it.
5. Test benign explanations and document missing or unreliable telemetry.
6. Assess impact and confidence; state what the evidence does and does not prove.
7. Recommend escalation or containment within the analyst's authority.
8. Record the query, evidence, conclusion, limitations and next action.

The full [analyst workflow](docs/ANALYST-WORKFLOW.md) is intended to be reusable across Splunk, Wazuh and other SIEM tools. Use the [outcome and mistake log](docs/INVESTIGATION-OUTCOMES-AND-MISTAKE-LOG.md) to document expected versus observed results, root causes, corrections and residual limitations; use the [case-note template](docs/CASE-NOTE-TEMPLATE.md) for repeatable evidence records and handoffs. The [common Splunk mistakes guide](docs/COMMON-SPLUNK-MISTAKES.md) provides a practical troubleshooting order.

## Run the included offline checks

From the repository root, use Python 3.11 or newer:

```bash
python scripts/validate_portfolio.py
python projects/splunk-soc-lab/tests/verify_lab.py
python projects/splunk-soc-lab/tests/verify_v2.py
```

These checks do not require a Splunk server. To perform a live lab, follow the [data ingestion guide](projects/splunk-soc-lab/data/README.md), install the app in a dedicated Splunk Enterprise lab and validate the searches and alert schedules there. Keep schedules disabled until reviewed.

## Repository structure

```text
.
├── README.md
├── docs/
│   ├── AI-SECURITY-RESEARCH.md
│   ├── ANALYST-WORKFLOW.md
│   ├── INVESTIGATION-OUTCOMES-AND-MISTAKE-LOG.md
│   ├── CASE-NOTE-TEMPLATE.md
│   ├── COMMON-SPLUNK-MISTAKES.md
│   ├── PERSONAL-PROJECTS.md
│   ├── PORTFOLIO-INTERVIEW-GUIDE.md
│   ├── PROJECT-CATALOG.md
│   ├── SPLUNK-WAZUH-CROSSWALK.md
│   ├── SPLUNK-LAB-VALIDATION.md
│   └── CREATE-GITHUB-REPOSITORY.md
├── projects/
│   └── splunk-soc-lab/           # Splunk dashboards, guides, datasets and lab app
├── scripts/
│   └── validate_portfolio.py
└── .github/workflows/
    └── validate.yml
```

## Permission record and responsible use

The Splunk lab collection is maintained as part of this portfolio under `projects/splunk-soc-lab/`. The written permission covering the incorporated content is documented in [LICENSE.md](LICENSE.md). The rest of the portfolio contains my own projects and research, with links to their original repositories and evidence.

All sample attack data is for controlled training. Use isolated systems, avoid real credentials and never run simulations against systems without explicit authorisation.

---

Maintained by **Praharsh Kumar** · [GitHub Profile](https://github.com/praharshkumar23).
