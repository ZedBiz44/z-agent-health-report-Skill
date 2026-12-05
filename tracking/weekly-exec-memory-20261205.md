# Amanda and Maggie weekly inspection execution memory

Date: 2026-12-05 | Agent: Cody | Status: Both approved installations verified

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
checks. Peak sampled command-subtree RSS plus swap was about 1352 and 1178 MiB,
respectively; these samples excluded the supervisor's process-group anchor.
The actual unchanged supervisor enforced its full 1536 MiB budget. Runtime schema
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

## Final acceptance

Runtime package source: `33da6c452542ff44ad3dd03a5899f5877edc6fa9`.
Source review: https://github.com/ZedBiz44/z-agent-health-report-Skill/pull/14

- Amanda: full installed weekly runner completed in 109.300 seconds. All nine
  categories retained, complete/allCommandsCompleted true, supervisor reason
  exit, code 0, no signal. Doctor partitions ran one plus 42 checks.
- Maggie: same package installed only after Amanda passed; full weekly runner
  completed in 100.317 seconds with the same nine-category completion and normal
  exit. Doctor partitions ran one plus 110 checks. Native registration-only
  inspection confirms her enabled Policy plugin adds 68 default checks;
  Amanda has no Policy health-check registration. This explains 111 versus 43
  without a missing-check discrepancy or a new policy change.
- Maggie's full supervised-tree sample, now including its verified anchor
  parent, peaked at 1,602,945,024 bytes (1528.6875 MiB) against 1536 MiB. This is
  limited sampled margin, not sustained-capacity acceptance. Amanda's earlier
  sample excludes the anchor and must not be compared as an identical metric.
- Both declared six-file packages match the runtime source manifest. Full
  configuration hashes and original container start times are unchanged.
  No Docker OOMKilled state. Maggie's unrelated collector files are unchanged.
- Both native skills-list results with explicit agent main show the skill
  eligible and model-visible. Both ready/coreReady checks returned HTTP 200.
- Eight focused tests, shared package and full-repository real-YAML validation,
  installed native Skill Creator validation and active-state validation pass.

Original failed artifacts remain unchanged. New complete artifacts:

- Amanda: `20261205T214842Z-88b82819-ed5d-4cdd-9605-1e4a1901b6ed.json`
- Maggie: `20261205T215053Z-709e6dea-17ff-4efe-9391-a660cc7d39ad.json`

Both are in the owning workspace's `artifacts/health-checks/`. Protected complete
before-images, deployment and invariant receipts, acceptance summaries, and
private raw results remain under each owning config's
`repair-backups/weekly-exec-memory-20261205/`.

The scratch acceptance assertion initially hardcoded Amanda's 43-check count
and therefore returned one for Maggie after the native runner had succeeded.
Corrected the assertion, then independently read every saved result, both
partition counts and native check registration. No duplicate full inspection
was run to correct that assertion. An initial native discovery call lacked
explicit agent ownership and startup-injected environment; reran that metadata
read with main and the existing gateway environment, without credential edits.

Existing browser, Codex-route, security and Maggie Policy-file warnings remain
visible for their separate disposition. No security clearance is implied by
completion of the runner. No restart, memory-limit increase, schedule change,
model change, external report send, other-agent installation or new job.
The next natural scheduled weekly invocation has not yet been observed.
