# Publish this portfolio as a new GitHub repository

The current GitHub integration available in this workspace can edit existing repositories, but it cannot create a brand-new repository. This bundle is prepared for a separate repository so the Wazuh portfolio remains untouched.

## Recommended repository name

`SOC-Analyst-Portfolio---Splunk`

This mirrors the existing companion repository name:

`SOC-Analyst-Portfolio---Wazuh`

## Option A — GitHub CLI

1. Download and extract `SOC-Analyst-Portfolio---Splunk.zip`.
2. Open a terminal in the extracted `SOC-Analyst-Portfolio---Splunk` folder.
3. Make sure Git and GitHub CLI are installed and you are authenticated with the correct GitHub account.
4. Run:

```bash
git init -b main
git add .
git commit -m "docs: create Splunk-first SOC analyst portfolio"
gh repo create praharshkumar23/SOC-Analyst-Portfolio---Splunk --public --source=. --remote=origin --push
```

The command creates a new public repository, adds `origin` and pushes the first commit.

## Option B — GitHub website

1. On GitHub, create a new **public** repository named `SOC-Analyst-Portfolio---Splunk`.
2. Do not initialise it with a README, licence or `.gitignore`, because this bundle already contains its own files.
3. Extract the ZIP locally.
4. Run `git init -b main`, `git add .`, `git commit -m "docs: create Splunk-first SOC analyst portfolio"`.
5. Add the new repository as `origin`, then run `git push -u origin main`.

## After publishing

- Open `README.md` on GitHub and confirm the animated header and executive-dashboard preview render.
- Keep `LICENSE.md` with the repository; it records the written permission covering the incorporated Splunk lab content.
- Run the workflow under `.github/workflows/validate.yml`.
- Keep the Wazuh portfolio at its current URL; this Splunk edition links to it rather than moving or overwriting it.

---

Maintained by **Praharsh Kumar** · [GitHub Profile](https://github.com/praharshkumar23).
