# Approved AGENTS size target

Date: 2026-12-05 | Agent: Cody | Status: Installed and verified on Victor

The helper used the older10,000–14,000UTF16 target while Jack approved12,000–17,000 for this fleet. Corrected the review boundary and displayed policy. Actual runtime limits, missing/Unknown handling, Hermes rules and the skill500-line check remain intact. No monitored Markdown, configuration, schedule or runtime cap changed.

Eight focused tests passed in UTF8 mode, including17,000/17,001, non-BMP UTF16 counting, independent runtime caps and missing coverage. The first Windows fixture run used cp1252 and could not encode emoji; this was a fixture-launch setting, not an agent fault. The package builder also needed POSIX-relative paths for its declared-file comparison on Windows. The complete four-file package rebuilt cleanly.

Published98cc30c before installation. Verified all four installed Victor files matched the known old package, retained its before-image at /root/cody-md-target-20261205, then installed and matched every package checksum. His real existing SSH-route read-only pilot measured19,954UTF16 with review_agents_target against17,000 and runtime cap24,000. No trimming or padding was performed. Fresh tail-rule/content acceptance remains part of the separate instruction-file cleanup work.

Targets: Victor update verified; other agents and Cody desktop excluded because they do not receive this Victor reporting helper. Existing schedules unchanged. Original scheduled weekly run not replayed. Native SKILL metadata was unchanged; a complete installed package and successful real helper task were verified.

Rollback: restore the exact four-file before-image and compare its original checksums. Owning records: health issue6 and GeneralTech issue118. Source PR15 is draft and main is unmerged.
