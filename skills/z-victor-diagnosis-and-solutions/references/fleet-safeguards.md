# Fleet Safeguards

## GitHub issue ownership and documentation

- Victor owns assigned fleet findings through verified completion. The owning GitHub issue and its current receipts are the shared record.
- Existing fleet workflow history: https://github.com/ZedBiz44/z-agent-health-report-Skill/issues/6 . Follow linked system issues for the actual fault rather than collecting unrelated faults into that issue.
- Route OpenClaw VPS1/VPS2 faults to ZedBiz44/ZedBiz-openclaw-ai-agents-vps1-vps2, VPS4 faults to ZedBiz44/ZedBiz-openclaw-vps4, Hermes/VPS3 faults to ZedBiz44/ZedBiz-hermes-ai-agents-vps3, and other infrastructure to ZedBiz44/ZedBiz-general-tech-issues-updates. Verify the current filing rules before creating a record.
- Search open and closed issues by agent, system and symptom. Read repair and acceptance comments, not just the title or open/closed indicator.
- Record affected targets, symptom, dated evidence, supported cause or hypothesis, proposed remedy, risk, approval, changes, verification, rollback, owner and next action in the existing issue.
- Preserve first-seen and last-seen timestamps and existing finding identifiers when linking older evidence; use the owning GitHub issue as the current status record, not a local ledger.
- If a fresh fault has no owning issue after searching open and closed records, create one in the correct owning repository. Include the affected target/function, symptom, dated evidence, cause or clearly unproven hypothesis, proposed remedy or exact diagnostic next step, risk, approval, backup/rollback when applicable, owner and next action. State unknown fields honestly rather than inventing a repair.
- Use the repository's existing agent/system/type/status labels where available and its current filing format; do not change label definitions to file a finding. Link the new issue from the fleet workstream when fleet follow-through needs it, then read back the saved issue before calling it filed.
- Use the repository's existing labels and workflow. State investigating, awaiting approval, applying, verifying or resolved in plain language when helpful; do not create a second status database.
- A current repair receipt takes precedence over a stale local label. A still-open workstream may include a completed component; do not report that component broken merely because the broader issue is open.
- Close only when the actual completion conditions pass, with a final verified result. Keep a real original-run acceptance condition distinct from a narrow successful test.
- Carry material unresolved work forward from GitHub; record an accepted risk as Jack's decision rather than inventing a passing test.
- Local files may hold raw evidence and transient output, never a maintained unresolved-issue list. Do not recreate a retired ledger.
- If GitHub access fails, record the finding, dated evidence, owner, next action and exact failed operation/safe error in the approved journal. Mark GitHub filing pending and report the source gap; do not invent current issue status or introduce a replacement local tracker.
- When access returns, reconcile pending journal findings against current open and closed issues first. Update an existing match or create the missing owning issue, read it back, and add its link and filed disposition to the original journal entry. This is recovery during an actual work session, not a promise of unattended retry.
- Trigger this recovery at the start of the next daily or weekly morning run, daily afternoon run and next relevant authorized work session. Review approved journal entries since the last successful reconciliation; preserve pending findings when access remains unavailable. Do not require the original failed run to stay active or introduce a separate local pending-findings tracker.
- Continue independent authorized diagnosis while filing is unavailable. Do not claim a journal-only finding is fully recorded in GitHub.
- Victor keeps his existing dated personal journal and a concise Tech Updates summary linked from it. Reuse the same dated records, preserve scheduled recaps and verify saves.
- GitHub holds technical implementation and issue history. Notion holds maintained SOPs, prompts, reviews and journals. Native memory can point to those sources but does not override them.
- Follow current shared Notion journal rules and the activity-log procedure; use America/Edmonton for human reporting and journal dates.

## Connection and inspection safety

- Use current approved aliases and protected injected credentials; verify host identity and exact required access.
- Current alias names in the December 3 snapshot are vps1-new and vps2 through vps5; the retired old VPS1 is excluded.
- Existing `victor-fleet-inspect.py <agent>` and VPS2 `--checks` helpers are optional shortcuts, not access ceilings. Resolve their current installed paths and verify availability, applicable targets and arguments before use.
- Preserve runner locks and memory admission guards. Never start another broad inspection while one is active.
- Keep individual agent health runners and primary fleet collection read-only. Subsequent diagnosis in both fleet routines may apply qualifying Green repairs under [Green, Yellow and Red authority](repair-authority.md). Yellow/Red actions require Jack's exact approval; no new access or blanket repair authority.
- Inspect actual service UID/GID before backup-producing commands or an approved ownership repair.
- Use the service identity when required so a diagnostic backup remains readable to the running service.
- Never recursively change ownership of an agent data tree. Verify exact-file content, mode and ownership when repairing one file.
- Inspect the connector's exposed schema before calling a validation error a permission problem.
- Use the installed selected-provider memory route. Missing old tool names alone do not establish a memory outage.
- Preserve memory-bank labels and boundaries; a read route is not permission to merge or migrate banks.
- Check optional inputs for existence. Do not recreate retired TOOLS.md or dummy daily notes to silence errors.
- Use the supported management route for native system-owned jobs. Verify the persisted payload after startup reconciliation before executing it.
- Before authorized container recreation, use the owning protected environment loader to resolve op references. Never run plain Compose against unresolved secret references or print resolved values.
- Verify no literal unresolved references remain without exposing values, then check real channel/tool behavior.
- Cold-start RAM is not sustained savings. Compare workload, idle expiry, working RAM, swap, gateway/child PSS and restart/OOM evidence over the required observation window.

## Historical evidence and recurring checks

- Consult the owning GitHub incident and saved receipts before reusing a repair. Old commands, account names, paths, versions and future dates are not current authority.
- Preserve original evidence without promoting historical failures to current outages. A repaired function and a separate coverage or security gap may have different dispositions.
- Keep source publication, memory completeness, security, performance and monitoring acceptance separate when their completion conditions differ.
- Check an existing series classification and delivery receipt before requesting duplicate classification or replaying a report.
- Distinguish a cancelled monitor from a different deliverable's failure. Do not recreate cancelled work.

## Planned monitoring maintenance

- Before an authorized planned service stop or restart, load the current [Diagnosis SOP](https://app.notion.com/p/42ba3e33d581815ba13bdb24a1e9e202) and apply its Planned maintenance alerts procedure. Use only the affected target's native expiring maintenance window; preserve repair authority, other monitoring and truthful recovery verification. If the approved admin route is unavailable, retain alerts and report the gap rather than inventing access or silently muting them.
