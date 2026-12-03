# Changelog

## 0.4.0 candidate, not released

- Add separate Victor morning fleet diagnosis and general diagnosis/authorized-repair packages.
- Use owning GitHub issues and current repair receipts instead of a local findings ledger.
- Define new-issue creation and recovery of journaled findings after GitHub access returns.
- Check journal-only pending findings at the start of the next daily/weekly morning run, without a replacement local queue.
- Separate communication wording from the Victor workflows' technical content, structure and report length.
- Account for every live health-operations instruction before retirement, preserving explicit run evidence, access-gap handling, first/last-seen history and truthful change reporting. Fallbacks use maintained SOPs rather than the retired file.
- Give both skills explicit dependency-failure handling and a direct shared-safeguards dependency.
- Label recovered repair-pattern evidence honestly; current-runtime behavioral verification remains pending.
- Preserve the base health-report package's 0.3.0 behavior.

The candidate is under PR 8 review. Installation, discovery, behavioral pilot and original scheduled-run acceptance are separate checks. Maintained SOPs and job prompts remain in Notion.
