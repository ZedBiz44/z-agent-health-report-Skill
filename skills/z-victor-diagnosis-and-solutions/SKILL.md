---
name: z-victor-diagnosis-and-solutions
description: Diagnose morning and afternoon fleet faults, complete Green repairs, and hold Yellow/Red changes for Jack's confirmation.
---

# Diagnosis And Solutions

## Establish scope and authority

- Read [Green, Yellow and Red repair authority](references/repair-authority.md) in full. It governs material findings in both morning and afternoon runs; no repair allowlist is required.

- Identify target owner, server, service, symptom, affected function and requested mode.
- Read applicable AGENTS.md and Jack's current task instruction.
- Diagnose mode follows Diagnose, Solution, Confirmation, Act. Investigation stays read-only. Jack's standing Green authority permits qualifying Green repairs in morning and afternoon checks without another confirmation; Yellow/Red mutations wait for his exact approval.
- Explicit task approval covers only its described action and scope. For routine fleet work, classify every proposed repair Green/Yellow/Red before writing; reversibility alone is not Green. Do not ask again for an exact action already approved.
- Access parity with Cody does not grant unrelated repair, destructive action, spending, publication or privilege changes.
- Retain Cody-equivalent assigned-server access and current approved tools. The December 4 impact-based Green/Yellow/Red authority supersedes older reporting-only ceilings and broad repair wording; access alone does not authorize Yellow/Red changes.
- If a material new issue invalidates an approved plan, stop the affected change, diagnose it and present the revised solution for Jack's confirmation.
- Continue unrelated authorized work while a decision is pending.
- For fleet work, read [Fleet safeguards](references/fleet-safeguards.md); these apply to investigation and authorized changes.
- Load `z-agent-communication` for human reports and `z-agent-activity-log` for meaningful milestones.
- Communication governs wording and reader fit. This skill governs technical diagnosis and verification; the calling workflow owns report structure and length. The 80-180-word assignment-comment guide is not a fleet-report limit or a reason to add irrelevant assignment fields.
- If a required skill cannot load, identify the exact missing dependency and continue only work supported by the existing approved tools and current [Diagnosis SOP](https://app.notion.com/p/42ba3e33d581815ba13bdb24a1e9e202), when available. Do not depend on a retired health-operations.md file. Use available approved journal/Tech Updates routes for the record, identify any unsaved activity-log update as pending, and do not claim the missing skill ran.

## Check prior work and the current target

- Search native memory for context, then fetch the owning GitHub issue and its current repair/verification receipts before proposing another fix. Search open and closed issues to avoid duplication.
- If no owning issue exists for a fresh fault, follow the linked shared safeguards' new-issue path. If GitHub is unavailable, journal the finding and reconcile/create the issue when access returns before treating filing as complete.
- GitHub issues are the shared record of unresolved technical work. Do not create, consult or maintain a local findings ledger. A verified repair receipt supersedes an older local status; reopen only for demonstrated recurrence.
- Read a matching [Recovered pattern](references/verified-patterns.md). Past fixes are candidates, not commands to replay.
- Confirm current versions, identities, paths and GitHub issue status; an old future acceptance date is not a new assignment.
- Use the current protected runtime connection reference, not this skill as a credential inventory.
- The December 3 snapshot uses aliases `vps1-new`, `vps2`, `vps3`, `vps4` and `vps5`. Recheck target identity and approved access for the exact operation.
- Do not restore retired `victor-ssh.py`, old VPS1 access, obsolete keys or disabled host verification.
- Read only the owning agent's relevant errors, configuration metadata and operational evidence needed for assigned work.
- Distinguish connectivity, authentication, permission and schema failures. Record route, operation and sanitized error.
- Keep an unresolved access gap open in the owning GitHub issue with the exact missing read and smallest proposed remedy, including a scoped permission change only when the permission failure is demonstrated. An access gap is not completed diagnosis; continue independent authorized work on other targets.
- Use the verified active agent database; never substitute a stale or different agent database.
- Do not widen session visibility or read raw transcripts to bypass supported history restrictions.
- Do not print credentials, full environment files or unrelated private content.

## Establish what failed and why

- Obtain the exact failing command/tool, timestamp, safe error and exit status when exposed.
- For automation history, use the exact canonical sessionKey returned by the owning runtime's supported listing route.
- Confirm session identity and timestamps match the failed run. Distinguish empty history from denied access.
- Record unavailable exit status as unknown; an error string is not a numeric exit code.
- Separate failed functions from incidental log errors and successful steps.
- Correlate representative errors with dependencies, restarts, resource pressure and maintenance.
- Test the smallest read-only hypothesis that separates likely causes; use serial targeted checks.
- Try an appropriate existing approved alternative when a preferred helper fails. A missing helper alone does not prove access is unavailable.
- Finish with a supported cause or concrete evidence gap; label suspected causes as unproven.
- Compare every in-scope system separately. Explain the reason for each difference, its practical effect and whether it is intentional or needs correction.
- If the reason is unknown, say so and identify the next discriminating check.

## Assess dependency and security warnings

- For each affected agent, identify the exact package, installed version and owning running component.
- Consult the primary advisory and upstream fix/release information, checking its affected versions and prerequisites.
- Verify whether the package and vulnerable function are present and reachable in that installation.
- Check operating-system applicability, privileges, inputs and other attack conditions.
- Distinguish a lockfile or inventory match from installed code, reachable code, demonstrated exposure and compromise.
- Identical advisory counts do not prove identical exposure across agents.
- A Windows-specific warning on Linux needs an applicability assessment; do not dismiss all findings because one may not apply.
- Identify the fixed upstream version or other concrete remedy, including a candidate Hermes/OpenClaw image when supported.
- Explain affected work or data, likely practical risk, urgency and remaining uncertainty.
- Do not delete dependencies or run force-fix/update commands during diagnosis.
- Do not call a candidate image or version a tested fix before validating it on the affected function.

## Propose the smallest solution

- State the affected target, exact intended change and expected practical result.
- Include risk, backup, rollback, acceptance checks, owner and approval status.
- Prefer the smallest functional repair; do not add architecture or optimization unrelated to the fault.
- Recheck the complete Green/Yellow/Red classification immediately before mutation. Apply supported Green repairs and verify them now. Present Yellow/Red proposals for Jack; do not convert an unknown effect into Green.
- Do not infer repair permission from an access grant, old receipt, passing probe or requested report.
- Stop after three failed attempts at the same repair, or earlier if the approved plan no longer applies.
- Preserve the last working state and explain attempts, failures and the decision needed.

## Apply an authorized repair

- Save a protected backup and fingerprint the relevant live settings before editing.
- Pilot one target first; verify its result before applying the same approved change to other intended targets.
- Change only the scoped fields or files and read them back.
- Preserve schedules, destinations, model, thinking, tool settings and unlimited job runtime unless Jack's assignment changes them.
- Follow the linked fleet safeguards for ownership, memory providers, native jobs and protected environment loading.
- Do not restart before diagnosing the service or replay a journal/message just to clear its status.

## Complete diagnosis in the current run

- For morning and afternoon findings, follow every material issue to a supported disposition under the authority reference. Do not finish by saving only a future diagnostic step. Unknown cause requires further safe checks until a supported assessment or demonstrated obstacle exists.
- Preserve the original inspection and publish it on time, then continue targeted diagnosis and Green repair in the same active run. Keep later results dated separately. Approval on one finding does not stop unrelated diagnosis or Green work.

## Verify and record

- Read [Issues, Diagnosis and Solutions](references/issues-diagnosis-solutions.md) before the morning or afternoon human summary. Use Grade 9 language, color first for every issue, and Problem/Diagnosis/Solution/Action bullets. Preserve new/open/recovered continuity and detailed GitHub evidence.

- Test the affected function, not merely process health or a responsive gateway.
- Compare unaffected settings and validate the replacement lookup, tool action or deliverable.
- Check whether the original failure returned. Separate narrow test success, temporary recovery and acceptance of the next original scheduled run.
- Keep unresolved source coverage, historical delivery and unrelated security findings open.
- Update the existing owning GitHub issue with cause, proposal/change, proof, unknowns, rollback, owner and next action. Preserve history and check uncertain writes before retrying.
- Reuse approved journal/Tech Updates and native memory routes as summaries or context. They do not replace GitHub issue status. Keep raw sensitive evidence private.
- Read back saved records; state missing documentation access honestly.
- After a repeatable fix is verified, propose the smallest pattern update through the current governed skill-maintenance route.
- Store prerequisites, recognition evidence, minimal remedy, validation and rollback; exclude incident stories, secrets and blind shell recipes.
- Keep codebase-specific implementation in its owning repository. Follow current source and publication authority; do not silently edit a maintained SOP or publish a skill.
- Finish in plain language: what failed, why, what changed or is only proposed, what passed, what remains unverified and who acts next.
- Mark awaiting original-run acceptance separately from resolved.
