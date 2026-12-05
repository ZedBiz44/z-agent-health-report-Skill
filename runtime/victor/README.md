# Victor collector adapter

Date: 2026-12-05 | Agent: Cody | Status: Deployed and verified

This source preserves the installed Victor collector's 17-agent roster and existing Ruby/Roy footer handling. Those live changes predate this repair and are absent from the canonical collector at the base commit. Their original publication gap is not explained by this repair. Replacing the live collector with the older canonical file would remove working behavior, so the installed adapter is versioned separately.

Only Victor's active collection helper is an approved deployment target. Other agents, runtime settings, schedules and desktop skills are excluded.

## Split-heading repair

The required-section matcher now accepts a single line wrap between words of an exact known section heading. It still requires a level-two Markdown heading, all expected words in order and no extra text. Blank lines, bullets and other headings cannot complete a partial heading. Raw report text and message IDs are not normalized or rewritten.

Inga's original five Discord messages were fetched by their saved IDs and matched the saved assembled text exactly. The original collector returns incomplete/Unknown with What Needs Attention missing. The repaired collector returns complete with the original declared Healthy rating. Removing the heading from the same private fixture still returns incomplete/Unknown. The original collection and its historical rating remain unchanged. Original content stays in private operational storage and is not published in this repository.

Fourteen collector tests passed, covering wrapped/multipart headings, every required section, missing sections, footer requirements, author/mode validation and pagination. Exact source comparison confirms that the deployed adapter differs only by the heading matcher and its call. Collection/network behavior and the existing roster/footer rules remain unchanged.

## Rollback

The exact pre-change collector is retained privately at `/root/cody-inga-collector-repair-20261205/collector.before.py` on the current Victor host. Preserve its recorded UID/GID and mode when restoring it atomically to Victor's installed collector path. No Gateway restart is needed for this freshly executed Python helper.

The owning implementation and approval record is [health-report issue 6](https://github.com/ZedBiz44/z-agent-health-report-Skill/issues/6). The next original scheduled collection remains separate from isolated fixture acceptance.

The deployed helper matches source commit `c9206321bc739f11919e223894b71707400c1233`, SHA256 `fc2f1a0872fdbce0a1a4014d2fe6cedf737191faf22955c3737afaa67487ac67`. Installed acceptance as Victor's user and the native skill validator passed. Container starts, configuration, schedules, other skill files and original historical evidence are unchanged. [Final verification and rollback receipt](https://github.com/ZedBiz44/z-agent-health-report-Skill/issues/6#issuecomment-7445914898).
