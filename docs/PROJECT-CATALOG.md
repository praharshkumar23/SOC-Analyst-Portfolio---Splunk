# SOC Project Catalogue — Splunk Lab

The Splunk investigation suite is one major collection within my unified SOC portfolio. It lives in [`projects/splunk-soc-lab/`](../projects/splunk-soc-lab/) and includes dashboard guides, Simple XML, screenshots, saved searches, scripts, app resources, reports, playbooks, datasets and offline verification suites. This catalogue sits alongside my [Wazuh investigations, SOC playbooks, CloudLog and focused Splunk projects](PERSONAL-PROJECTS.md).

## Dashboard catalogue

| # | Dashboard area | Guide | Simple XML |
|---:|---|---|---|
| 1 | SSH authentication | [SSH Log Analysis](../projects/splunk-soc-lab/SSH_LOG_ANALYSIS.md) | [SSH dashboard](../projects/splunk-soc-lab/xml/ssh_dashboard.xml) |
| 2 | Web traffic / Apache | [Web Traffic Dashboard](../projects/splunk-soc-lab/WEB_TRAFFIC_DASHBOARD.md) | [Web dashboard](../projects/splunk-soc-lab/xml/web_traffic_dashboard.xml) |
| 3 | DNS | [DNS Log Analysis](../projects/splunk-soc-lab/DNS_LOG_ANALYSIS.md) | [DNS dashboard](../projects/splunk-soc-lab/xml/dns_dashboard.xml) |
| 4 | FTP | [FTP Log Analysis](../projects/splunk-soc-lab/FTP_LOG_ANALYSIS.md) | [FTP dashboard](../projects/splunk-soc-lab/xml/ftp_dashboard.xml) |
| 5 | SMTP / email | [SMTP Log Analysis](../projects/splunk-soc-lab/SMTP_LOG_ANALYSIS.md) | [SMTP dashboard](../projects/splunk-soc-lab/xml/smtp_dashboard.xml) |
| 6 | DHCP | [DHCP Log Analysis](../projects/splunk-soc-lab/DHCP_LOG_ANALYSIS.md) | [DHCP dashboard](../projects/splunk-soc-lab/xml/dhcp_dashboard.xml) |
| 7 | Network tunnels | [Tunnel Log Analysis](../projects/splunk-soc-lab/TUNNEL_LOG_ANALYSIS.md) | [Tunnel dashboard](../projects/splunk-soc-lab/xml/tunnel_dashboard.xml) |
| 8 | AWS GuardDuty | [GuardDuty Analysis](../projects/splunk-soc-lab/AWS_GUARDDUTY_ANALYSIS.md) | [GuardDuty dashboard](../projects/splunk-soc-lab/xml/guardduty_dashboard.xml) |
| 9 | Windows Event Logs | [Windows Event Log Analysis](../projects/splunk-soc-lab/WINDOWS_EVENT_LOG_ANALYSIS.md) | [Windows dashboard](../projects/splunk-soc-lab/xml/windows_dashboard.xml) |
| 10 | Firewall | [Firewall Log Analysis](../projects/splunk-soc-lab/FIREWALL_LOG_ANALYSIS.md) | [Firewall dashboard](../projects/splunk-soc-lab/xml/firewall_dashboard.xml) |
| 11 | Sysmon | [Sysmon Dashboard Guide](../projects/splunk-soc-lab/SYSMON_DASHBOARD.md) | [Sysmon dashboard](../projects/splunk-soc-lab/xml/sysmon_dashboard.xml) |
| 12 | Active Directory | [AD Dashboard Guide](../projects/splunk-soc-lab/AD_DASHBOARD.md) | [AD dashboard](../projects/splunk-soc-lab/xml/ad_dashboard.xml) |
| 13 | PowerShell | [PowerShell Dashboard Guide](../projects/splunk-soc-lab/POWERSHELL_DASHBOARD.md) | [PowerShell dashboard](../projects/splunk-soc-lab/xml/powershell_dashboard.xml) |
| 14 | VPN access | [VPN Dashboard Guide](../projects/splunk-soc-lab/VPN_DASHBOARD.md) | [VPN dashboard](../projects/splunk-soc-lab/xml/vpn_dashboard.xml) |
| 15 | Endpoint / ransomware activity | [EDR Dashboard Guide](../projects/splunk-soc-lab/EDR_DASHBOARD.md) | [EDR dashboard](../projects/splunk-soc-lab/xml/edr_dashboard.xml) |
| 16 | Microsoft 365 | [M365 Dashboard Guide](../projects/splunk-soc-lab/M365_DASHBOARD.md) | [M365 dashboard](../projects/splunk-soc-lab/xml/m365_dashboard.xml) |
| 17 | AWS CloudTrail | [CloudTrail Dashboard Guide](../projects/splunk-soc-lab/CLOUDTRAIL_DASHBOARD.md) | [CloudTrail dashboard](../projects/splunk-soc-lab/xml/cloudtrail_dashboard.xml) |
| 18 | Suricata IDS | [Suricata Dashboard Guide](../projects/splunk-soc-lab/SURICATA_DASHBOARD.md) | [Suricata dashboard](../projects/splunk-soc-lab/xml/suricata_dashboard.xml) |
| 19 | Data loss prevention | [DLP Dashboard Guide](../projects/splunk-soc-lab/DLP_DASHBOARD.md) | [DLP dashboard](../projects/splunk-soc-lab/xml/dlp_dashboard.xml) |
| 20 | SOC executive overview | [Executive Dashboard Guide](../projects/splunk-soc-lab/EXECUTIVE_DASHBOARD.md) | [Executive dashboard](../projects/splunk-soc-lab/xml/executive_dashboard.xml) |
| 21 | MITRE ATT&CK coverage | [Coverage Dashboard Guide](../projects/splunk-soc-lab/COVERAGE_DASHBOARD.md) | [Coverage dashboard](../projects/splunk-soc-lab/xml/coverage_dashboard.xml) |

## Detection and hunting material

| Collection | Included content |
|---|---|
| [Foundation alert rules](../projects/splunk-soc-lab/alerts/savedsearches.conf) | 5 scheduled search definitions |
| [Feed-specific detection rules](../projects/splunk-soc-lab/detections/savedsearches.conf) | 28 additional search definitions, including one cross-source risk analytic |
| [Detection guide](../projects/splunk-soc-lab/detections/README.md) | Rule purpose, source fields, thresholds and interpretation |
| [ATT&CK catalogue](../projects/splunk-soc-lab/mitre-attack/README.md) | 27 single-feed rules mapped to 18 ATT&CK technique/sub-technique IDs |
| [Threat hunting](../projects/splunk-soc-lab/threat-hunting/README.md) | 51 read-only SPL hunt questions and queries |
| [Coverage lookup](../projects/splunk-soc-lab/lookups/soc_coverage.csv) | Detection-to-technique mapping |

The package builder disables all 33 packaged searches by default. Review the search owner, index, sourcetype, time range, schedule and expected result before enabling any alert in a lab.

## Incident reports and playbooks

### Incident reports

| ID | Case |
|---|---|
| INC-001 | Remote desktop activity and local group change |
| INC-002 | Invoice link and mailbox forwarding |
| INC-003 | File impact on a shared volume |
| INC-004 | Restricted data movement |
| INC-005 | Unusual DNS channel |
| INC-006 | Cloud audit interruption |
| INC-007 | Directory privilege and audit changes |

Open the [incident report index](../projects/splunk-soc-lab/incident-reports/README.md). Evidence cards and records in the included lab are synthetic training fixtures. They should be treated as training fixtures, not real incident evidence.

### Response playbooks

The [playbook index](../projects/splunk-soc-lab/playbooks/README.md) contains ten tabletop procedures covering triage, remote access, mail, endpoint activity, data loss, DNS, cloud, identity and perimeter activity. These are guidance documents; the included app does not execute response actions.

## Data and validation

- [19 synthetic datasets and ingestion instructions](../projects/splunk-soc-lab/data/README.md)
- [Splunk app installation guide](../projects/splunk-soc-lab/splunk-app/README.md)
- [Offline verification plan](../projects/splunk-soc-lab/tests/README.md)
- [Offline validation results](SPLUNK-LAB-VALIDATION.md)

The included dataset count is 107,700 records. Nine generated feeds account for 90,000 records; the rest are separate foundation datasets. Offline tests do not replace a live Splunk import and search validation.

---

Maintained by **Praharsh Kumar** · [GitHub Profile](https://github.com/praharshkumar23).
