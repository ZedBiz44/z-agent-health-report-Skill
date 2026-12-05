# Amanda and Maggie weekly inspection execution memory

Date: 2026-12-05 | Agent: Cody | Status: Pilot verified; rollout in progress

Jack approved diagnosis and repair on Amanda and Maggie, Amanda first. Other
agents, container limits, supervisor policy, credentials, schedules and models
are outside this deployment.

## Cause and measured correction

OpenClaw 2026.11.6 `supervisor-0fBIlimH.mjs` computes a physical child-process
tree budget from the smaller of one quarter of effective memory and half of
effective memory minus supervisor RSS. The effective 6 GiB container allocation
therefore gives these commands 1536 MiB. The supervisor sums RSS plus swap over
the launched command and descendants and cancels with reason `memory-limit`.
This is independent of Docker OOM/restart status.

An Amanda doctor-only pilot, using the installed supervisor and unchanged
admission/lock guards, reproduced SIGKILL at an observed 1553 MiB. The doctor
process retained a large loaded graph while several SQLite inspection workers
were alive. Original Maggie gateway_exec/process transcript confirms the same
supervisor termination reason, rather than only an agent-written summary.

The supported doctor `--lint --only core/doctor/runtime-tool-schemas` and
complementary `--lint --skip core/doctor/runtime-tool-schemas` each run in a fresh
CLI lifetime. Amanda measured one plus 42 checks, preserving all 43 default
checks. Peak sampled process-tree RSS plus swap was about 1352 and 1178 MiB,
respectively, under the original 1536 MiB supervisor budget. Runtime schema
inspection passed; the complementary inspection retained three warnings.

The runner combines both outputs into its existing doctor result. It preserves
findings, per-part commands/exit codes, total coverage and failure evidence.
Malformed output, process termination or incomplete partition metadata makes
the aggregate incomplete and unsuccessful. Valid advisory findings retain
`ok=false`; a completed inspection is not a health pass.

## Scope and release

Only the runner implementation changes. The normal one-runner workflow, active
configuration/database validation, overlap lock, memory admission guards,
positive request probe deadlines, unlimited process waiting and all other
checks remain. No supervisor patch, heap override or environment injection is
part of the final repair.

Eight focused runner tests and the real-YAML OpenClaw package validator passed.
The live native Skill Creator validator also passed the existing entrypoint.
The six-file clean runtime package and exact manifest are under `dist/`.
Installed entrypoint/reference/queue differences from source were only trailing
blank lines. Maggie's two additional collector files differ from current source
and are unrelated; preserve them byte-for-byte outside the declared package.

Deploy the exact committed package on Amanda, retaining a full before-image and
configuration/start-time receipt. Verify the installed native validator and all
nine weekly categories through the same installed supervisor with the original
1536 MiB bound. Only after acceptance install the same package on Maggie and
repeat. Original failed artifacts remain unchanged. No report announcement is
required for these acceptance tests.

Rollback: restore only the declared six package files from that agent's protected
before-image, verify hashes and retain diagnostic receipts. No gateway restart
or database restoration is needed for this script-only change.

## Attempts retained

Initial scratch harness syntax and private-directory ownership were corrected
before relying on a result. A diagnostic environment-only heap experiment was
not valid evidence because the host launcher sanitizes NODE_OPTIONS. A direct
Node heap-flag experiment still crossed the bound and was abandoned; neither
experiment was deployed. One invalid experimental flag returned a failed
subcommand despite the scratch wrapper exiting zero; retained subcommand output
was checked, not treated as a pass. The final repair uses supported check
selectors, not either heap approach.

Owning workstream: https://github.com/ZedBiz44/z-agent-health-report-Skill/issues/6
