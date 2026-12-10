# z-agent-health-report

Repository bundle: 0.4.0 release candidate

Base health-report package: 0.3.0, with behavior unchanged. Two separate Victor specialist packages are installed on Victor; their December 4 revision applies standing Green/Yellow/Red authority to morning and afternoon follow-through. Installation and original scheduled-run acceptance are recorded separately in the linked workstream.

This repository is the technical source of truth for the ZedBiz agent health-report skill. It gives an OpenClaw or Hermes agent a lean, read-only daily or weekly health check and a short human-readable report.

## What It Does

Victor's fleet-summary reference also carries Jack's December 6 fleet-wide acceptance of the trusted-team access design and his December 10 extension. The exact warning-level multi-user heuristic, broad Discord-member, unpinned plugin and Marsha hook-session warnings are suppressed in the audit and omitted from routine human summaries for the whole approved team. The native audit now reports zero warnings for these checks. Other findings, missing integrity metadata and demonstrated unauthorized access remain reportable. This does not change the individual read-only checks or their saved evidence.

- Runs the approved OpenClaw or Hermes health commands for the current platform.
- Separates passed checks, findings, failures, and checks that could not run.
- Uses clear `Healthy`, `Warning`, or `Needs Attention` status.
- Reports exact approved notices without hiding them.
- Separates current operating problems from security actions, maintenance notices, historical records, and optional items.
- Dates saved OpenClaw delivery failures instead of treating every retained record as a new failure.
- Makes no intentional configuration or service changes.

## What It Does Not Do

- It does not repair, restart, update, install, or reconfigure anything.
- It does not audit the VPS host, Docker, firewall, backups, billing, or operating system.
- It does not prove that every skill, plugin, external API, or business workflow works.
- It does not decide whether an expected agent report is missing.
- It does not automatically create GitHub issues.

## Installation

Install the `z-agent-health-report` folder in the target agent's workspace skills directory. Preserve the folder name exactly.

Restart or reload only when the target runtime requires it and the operator is authorized to do so. Verify discovery from a fresh agent session after deployment.

## Usage

Ask the agent for one mode:

- `Run the daily agent health report.`
- `Run the weekly agent health report.`

The agent should return the report defined in [SKILL.md](SKILL.md) and make no repairs.

The agent must identify whether its runtime is OpenClaw or Hermes and run only that platform's command set.

The `scripts/summarize-openclaw-queues.py` helper opens the current agent's OpenClaw database read-only and returns only counts and timestamps. It never reads message payloads. The optional `scripts/collect-discord-reports.sh` helper gives the designated fleet-summary agent a deterministic roster check. It accepts both direct OpenClaw reports and Hermes reports with a platform-added delivery header, trims status whitespace, and retains the report sections needed for the summary. It reads only `#agent-health-report` and does not change agent health.

## Validation

Validate the repository with the current `z-ai-skill-developer` validator:

```text
python scripts/validate_skill.py <path-to-z-agent-health-report-folder>
```

Also test from fresh agent sessions. A file-exists check is not sufficient proof that the skill is discoverable and usable.

## Operating Guidance

The Notion SOP is the human operating guide. This GitHub repository remains authoritative for the skill instructions and change history.

Build and pilot work is tracked in [GitHub issue #1](https://github.com/ZedBiz44/z-agent-health-report-Skill/issues/1).

## Victor Specialist Skills

This repository also owns two separate Victor packages:

- [Morning Fleet Diagnosis](skills/z-victor-morning-fleet-diagnosis/SKILL.md) owns the existing morning collection, evidence reuse, targeted follow-through and concise report.
- [Diagnosis And Solutions](skills/z-victor-diagnosis-and-solutions/SKILL.md) owns assigned fault investigation, scoped remedies and verification of authorized repairs. It can be used outside the morning review.

Each package's `SKILL.md` is authoritative for that skill. GitHub issues and their current verification receipts are the shared record of unresolved technical work. Neither specialist maintains a local findings ledger. Local artifacts may hold evidence only.

Use the morning skill for Victor's existing daily/weekly fleet summaries and the diagnosis skill for significant findings or separately assigned infrastructure diagnosis. Do not use them as an access grant, a new scheduler, or permission for unrelated changes. Individual agent health checks remain read-only.

Install each complete named directory under `skills/` through the target runtime's approved route. Do not install this authoring repository wholesale or copy these nested skills into the base health-report package. Include all three diagnosis references, including repair-authority.md. Validate packages with the current Z AI Skill Developer validator and the target OpenClaw Skill Creator validator, then verify native discovery and one real task. Source publication, installation, discovery and successful task execution are separate results.

The Notion Skills SOPs are the maintained human operating guides; the linked Jack-Work assignment tracks this change. Neither the SOPs nor job prompts are maintained as parallel documents in GitHub.

### When to use

Use the base health-report skill for an individual agent's approved read-only check. Use the morning specialist for Victor's existing fleet summaries and the diagnosis specialist for assigned faults and authorized repairs.

### Do not use

Do not use any package to expand access, bypass Jack's approval boundaries, create schedules or expose secrets. Publishing these technical sources does not approve a production repair or prove deployment.

## Weekly Markdown-size audit

Victor's existing weekly morning review now performs a serial read-only size inventory across the approved fleet. It compares OpenClaw AGENTS with the ZedBiz preferred range and current runtime budgets, respects Hermes context/memory rules, checks skill-entrypoint line counts, and preserves unknown coverage. Files are never trimmed automatically.

Build with `python3 scripts/build-victor-morning-package.py`. Install the complete `dist/z-victor-morning-fleet-diagnosis/` package and verify `dist/victor-morning-manifest.json`, together with the required diagnosis package and its current manifest. The private result artifact belongs to existing weekly evidence and GitHub issue follow-through, not a local issue ledger. Human procedure and job prompt remain maintained in the existing Notion SOP.

## Green, Yellow and Red authority

Victor uses [the impact-based authority reference](skills/z-victor-diagnosis-and-solutions/references/repair-authority.md) for full targeted diagnosis and qualifying Green repairs in both morning and afternoon runs. No repair allowlist is required. Green requires every condition to pass; uncertainty, interruption, configuration/code/package/database/shared-service changes are at least Yellow. Destructive/data/credential/security/restore actions are Red. Yellow/Red changes await Jack's exact approval. Routine report filing and configured delivery remain authorized. Individual health runners and primary collection remain read-only. A delivered summary, unknown cause or stored next-action sentence does not complete diagnosis.

Build both exact runtime packages with python3 scripts/build-victor-packages.py; verify both dist manifests and native validators before installation. The maintained human process and job messages stay in the Notion SOPs.

## Human summaries and continuity

Victor's morning and afternoon human summaries use [Issues, Diagnosis and Solutions](skills/z-victor-diagnosis-and-solutions/references/issues-diagnosis-solutions.md): Grade 9 language, color-first issue headings, Problem/Diagnosis/Solution/Action bullets, and explicit new/open/recovered continuity. Technical GitHub records retain their detail. Passing health probes or complete collection never silently resolve unfinished functional, email/authentication or security findings. Report length may expand to explain each material issue; the configured destination is changed only by Jack's explicit direction.

## Clarified report delivery

The regular daily/weekly morning fleet report stays in Discord. The same morning run sends a separate Issues, Diagnosis and Solutions report to the existing approved Telegram route when material issues, Green repairs or decisions/obstacles warrant it; no issue means no empty Telegram issue message. Afternoon Telegram remains one fuller fleet report covering scheduled reports, live/server/monitor evidence, backups, current and ongoing issues, recoveries and follow-through. No new schedule, duplicate collector or changed repair authority. Native send receipts, not dry-runs or draft generation, establish actual Telegram delivery.
