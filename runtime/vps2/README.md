# VPS2 health-runner adapter

Date: 2026-12-05 | Agent: Cody | Status: Deployed and verified

This adapter preserves the installed VPS2 lightweight gateway/channel probes and memory thresholds. It changes only the weekly CLI executable selection. The canonical runner receives the same resolver, while retaining its existing platform behavior.

The installed VPS2 runner predates this change and differs from the main repository runner. Its prior SHA256 is `e0744a9629a37956f4435215089ea1511f74e09d5ee47db9426326d4af707bc3`. The original reason this live adapter was missing from main has not been established. Replacing it with the main runner would remove working lightweight probes, so this narrow repair preserves the installed adapter.

Only Frank and Suzy are approved deployment targets. Harry's health runner, other agents and Cody's desktop are excluded. Harry has a separate approved browser-path repair tracked in the same issue.

## Behavior

- Resolve Frank, Suzy and Harry's known VPS2 state roots to their own installed CLI under `/opt/openclaw-<agent>/node_modules/.bin/openclaw`.
- Validate that the selected file exists and is executable by the current user. Never fall back to another agent's CLI.
- Keep normal PATH lookup for other platform layouts in the canonical runner.
- Preserve report locks, active-state/config/database checks, sequential execution, admission limits, result retention and positive probe deadlines.
- Keep the installed skill instructions and other helpers unchanged. This is a helper-only repair, not a full skill replacement.

## Verification and rollback

Cody verified the Frank pilot on December 5 under Frank's actual service identity and process environment. The installed resolver chose Frank's own executable. Version and targeted configuration validation completed with exit zero, using the existing report lock and service memory-admission readings. After publishing source commit `23e71c90567c940c01b061b506ee311172914a1b`, Suzy received the identical runner bytes and passed the same checks. Both installed runners have SHA256 `9dc2cc15e7899f7f2c4ddba6a3f65a0c6435915fcf5ff29294b379710af657fd`. No full weekly report was replayed.

Four resolver tests, six existing runner tests, both installed native skill validators and rollback-file checks passed. Structural comparison proves the database/configuration checks, memory sampling and execution guards are unchanged, and all six weekly argument lists retain their flags. All three agents pass readiness with original service starts and schedule definitions unchanged.

[Final deployment and separate Harry browser receipt](https://github.com/ZedBiz44/ZedBiz-openclaw-ai-agents-vps1-vps2/issues/691#issuecomment-7445769270)

Before-images, metadata, private diagnostic output, configuration hashes and schedule-definition hashes are in `/root/cody-vps2-path-repair-20261205` on VPS2. Restore the corresponding runner before-image with its recorded owner and mode to roll back. Next original weekly-run acceptance remains separate from targeted testing.

[Approval, diagnosis and deployment record](https://github.com/ZedBiz44/ZedBiz-openclaw-ai-agents-vps1-vps2/issues/691)
