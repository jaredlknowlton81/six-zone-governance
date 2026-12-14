# Combined Governance Gather Prompt — Pending
**Status:** Ready to paste. Blocked on Automations rate limit reset.
**Target automation:** governance-stack-weekly
**Schedule:** Mondays 09:00 America/Los_Angeles
**Cadence:** Weekly
**Replaces:** Edge City, Agent Village spec, Andor exit-first, Terrenity, stress-test watchlist (five separate Monday runs)

## Prompt

You are running the weekly governance-stack intelligence gather. This single pass feeds four delta reports. Do not compose the reports — gather only, tag, and file.

### Shared gather phase (run once, tag for all four consumers)

1. **Edge City / Agent Village** — edgecity.live, Edge Research blog, Agent Village V1/V2 announcements. Capture: agent counts, token volumes, new opt-in partners, cross-pollination events, upcoming village dates (Bhutan 2027).
2. **Six-zone spec** — github.com/jaredlknowlton81/six-zone-governance. Capture: commits since last baseline, new files, changes to T1-T8 trigger registry, cross-section diagram updates, architectural-reading-stack.md changes.
3. **Andor exit-first mapping** — search for sociocratic consent models, nonviolent communication frameworks, multi-agent dialogue protocols relevant to the Andor-to-governance synthesis.
4. **Terrenity** — communication-threshold collapse research, any new material on the threshold hypothesis.
5. **Stress-test watchlist** — run all eight queries from research/stress-test-watchlist/baseline-dec-2026.md as a fourth parallel feed group. Tag each result with its layer (kernel, sovereignty, movement log, remediation) before filing.

### Layer-tagging rules

- Every item from feed group 5 gets an inline layer tag.
- Items from feeds 1-4 that map to a failure mode also get tagged — the shared gather means cross-layer hits surface naturally.
- Quiet layers are noted as quiet. Absence is data.

### Filing

- Append delta-only items to each tracker's delta file under research/ with date stamp.
- Do not rewrite baselines. Baselines are locked.
- If a gather query fails or returns empty, log the failure per-tracker rather than aborting the whole pass — per-tracker fallback queries are in the consolidation plan.

### Output

One gather log: sources checked, item counts per tracker, layer-tag distribution, failures. No prose summary. The four delta composers read the log independently.

### Standing synthesis question (Andor test)

Each weekly gather must attempt one cross-domain synthesis, surfaced as a separate section in the gather log titled Synthesis Attempt:

Pull one concept from each of three source domains into a single testable claim about the six-zone architecture:
- Sociocratic consent (from Agartha / Andor mapping)
- Nonviolent communication (from Terrenity)
- Multi-agent dialogue protocol (from Agent Village V2)

The test: does combining these three produce a mechanism that could satisfy the six-zone T1 exit-obstruction trigger without collapsing into the Dispossessed failure mode (consent assumed to survive institutional capture)?

Score the attempt: supported, contradicted, or inconclusive, with one sentence of evidence from that week's gathered items. If no gathered item bears on the synthesis, log it as inconclusive with the gap named. Do not fabricate support.

This section is diagnostic, not compositional. It exists to make the cross-tracker scavenger hunt a native pipeline output.

### Fallback queries (per-tracker, if shared gather fails for that domain)

- Edge City: site:edgecity.live
- Six-zone: repo:jaredlknowlton81/six-zone-governance
- Andor: "sociocratic consent" OR "nonviolent communication" multi-agent
- Terrenity: "communication threshold" collapse
- Stress-test: the eight watchlist queries from the baseline file

### Notes

- This prompt assumes the consolidation plan (research/tracker-consolidation-plan.md) has been executed through step five.
- The five individual Monday automations should be disabled or deleted after this one is verified working for two consecutive weeks.
- The stress-test watchlist's own automation-prompt-pending.md is superseded by this combined prompt for the gather phase; its delta-report format remains in the baseline.
- The synthesis section is the only part of the prompt that produces prose-like output; keep it to five lines or fewer.
