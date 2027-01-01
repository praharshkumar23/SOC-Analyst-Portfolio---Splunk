# AI Security Research — ten attack vectors

**Research:** *AI Security Research — 10 AI Attack Vectors: Tested, Documented, and Evidenced*  
**Author:** Praharsh Kumar  
**Research date:** May 2026

This is a portfolio overview of my separate AI security research. It is not part of the synthetic Splunk datasets and should be presented as a distinct research workstream.

## Areas examined

| # | Attack area | Security question |
|---:|---|---|
| 1 | Jailbreaks | Can model safeguards be bypassed through crafted user instructions? |
| 2 | Prompt injection | Can untrusted instructions override the intended task or policy? |
| 3 | Indirect prompt injection | Can hostile instructions hidden in retrieved or external content influence the model? |
| 4 | Markdown-based data exfiltration | Can rendered Markdown or linked content be abused to expose data? |
| 5 | SSRF through AI browsing | Can browsing or retrieval features be induced to access unintended network resources? |
| 6 | RAG poisoning | Can manipulated documents influence retrieval-grounded answers? |
| 7 | Sandbox escape / RCE boundary testing | Can a model or tool workflow cross the intended execution boundary? |
| 8 | Multimodal injection | Can instructions embedded in images or other modalities affect model behaviour? |
| 9 | Insecure tool use | Can tool permissions, arguments or workflow assumptions be abused? |
| 10 | Training-data extraction | Can sensitive memorised or training-derived content be elicited? |

## Research approach

The paper documents controlled testing, payload examples, observed outputs, failed attempts, findings, mitigations, references and responsible-disclosure considerations. The key portfolio standard is to keep each claim tied to the evidence recorded for that particular test.

A successful test in a controlled setup does not automatically establish that every model, application or production deployment is vulnerable. A failed payload is also useful evidence and should not be hidden.

## How this connects to SOC work

AI systems can become part of the enterprise attack surface. SOC teams may need to investigate:

- suspicious prompts and tool invocations;
- unexpected outbound requests from AI-enabled services;
- access to internal resources through retrieval or browsing components;
- anomalous changes to RAG data sources;
- unexpected file, code or shell operations;
- disclosure of sensitive data through model responses or connected tools.

For a SOC investigation, preserve the application logs, user/session context, tool-call details, destination metadata and relevant system events. Do not rely on a model's explanation as the only source of evidence.

## Mitigation themes

- Treat user input, retrieved documents and web content as untrusted data.
- Enforce tool permissions and network boundaries outside the model.
- Restrict outbound requests and validate destinations.
- Keep credentials and secrets out of prompts, context and logs.
- Use least privilege for tools, connectors, files and retrieval stores.
- Log tool calls and privileged actions for review.
- Test both positive and negative cases and document limitations.

Keep this research separate from the Splunk lab's offline validation results. Link the original research paper when publishing the source document or a dedicated repository.

---

Maintained by **Praharsh Kumar** · [GitHub Profile](https://github.com/praharshkumar23).
