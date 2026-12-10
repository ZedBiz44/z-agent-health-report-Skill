# ZedBiz Approved Health Notices

These notices were verified on September 16, 2026. Keep them visible under Approved Notices. Stop applying an exception when its exact condition changes.

## OpenClaw Fleet

- `gateway.auth.token` under `core/doctor/security` is an approved retained setting. Its configuration file must remain owner-only and no token value may appear in a report.
- `models.weak_tier` is approved only when it identifies `openai/gpt-6-astra` as below the GPT-5 family. GPT-6 Astra is the approved current model; that version-name comparison is not a failure.

## Accepted OpenClaw Security Audit Warnings (December 10, 2026)

Jack accepted these warning-level findings for the trusted team on December 10, 2026. The audit suppresses them in `security.audit.suppressions`. Do not report them under Still open, Security actions, Approved notices, or requests for another access decision. Do not ask Jack to decide them again.

- `security.trust_model.multi_user_heuristic` on all OpenClaw agents. The agents run as trusted team assistants with Discord allowlist ingress and unsandboxed runtime tools.
- `channels.discord.allowlisted_groups.broad_members` on Amanda, Edith, Marsha, Victor, Frank, Rocky, Terry, GohZed, Grogar, Inga, Vivian and Wilma. The existing private channels and explicit user and bot overwrites are accepted. A new channel, changed permission overwrite, or public visibility is still a new security action.
- `plugins.installs_unpinned_npm_specs` on every agent with npm plugins. The current plugin versions are accepted for now. A new plugin or a changed install spec is still a new supply-chain finding.
- `hooks.default_session_key_unset` on Marsha only. The generated hook session key is accepted.

The audit still shows an informational `security.audit.suppressions.active` line. That is a transparency notice, not a warning. Do not report it as a warning.

This changes reporting only. Keep channel access, permissions, tools, health checks, job schedules and delivery routes intact. Any warning outside this list must still be reported.

## VPS1 OpenClaw Agents

- The internal `core/doctor/security` LAN-bind warning is approved only while Docker publishes the agent gateway to `127.0.0.1` on the host and the public agent domain continues through the intended Caddy proxy. A host binding of `0.0.0.0`, an unexpected published port, or failed HTTPS check is a new security action.
- `channels.discord.allowlisted_groups.broad_members` is approved only for the existing private agent channels. The Discord guild `@everyone` role was verified as denied `ViewChannel`; only explicit approved user and bot overwrites remain. A new channel, changed permission overwrite, or public visibility is a new security action. The December 10 accepted list extends this to the 12 agents named above.

## Rocky

- `core/doctor/skill-workshop-relocation` with one preserved legacy backup root is approved maintenance. The backup ID is `2026-09-01T18-22-51.068Z-a2f06d2b`; OpenClaw state records identify `main` as its owner. The backup differs from Rocky's current Workshop copy and must remain preserved. A second root, different backup ID, damaged manifest, or ownership change is a new finding.
