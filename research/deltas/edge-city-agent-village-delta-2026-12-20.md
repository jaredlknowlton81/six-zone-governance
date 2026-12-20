# Edge City / Agent Village Delta
**Baseline:** Locked. Feeds from governance-stack-weekly gather.
**Consumers:** Edge City tracker, Agent Village V1/V2 tracker.
**Prior delta:** research/deltas/edge-city-agent-village-delta.md (2026-12-17)

## 2026-12-20

### 1. Nightly Intent Loop — Pre-Consent Gate Above ODIN

Source: Cosmos Institute write-up, "From Personal Agents to Community Infrastructure" (Dec 14) and Edge City results thread (Dec 15).

Agents reread the day's conversations each night and suggested things their humans might want to do. Residents approved 192 of 412 ideas via Telegram. Only approved ideas could proceed to matching.

**Crosswalk implication:** This is a resident-level consent gate that sits *above* ODIN — before any Zone 3 interoperability (Index negotiation) fires. It strengthens the Zone 5 (Local Governance & Consent) pattern already flagged as "empirically supported" in AGENT-VILLAGE-V2-ONE-PAGE-BRIEF.md, and it is not represented in the research.edgecity.live architecture diagram. The diagram shows APPROVAL.MD as the consent surface; the nightly loop is a second, temporal consent surface.

**Gap:** No structural record of which suggestions were rejected and why. Rejection rationale is not logged — only approvals. This weakens T6 (verified contradiction) coverage: a resident's silent non-approval cannot be distinguished from agent non-suggestion.

### 2. Goal-Drift Study — First Quantified T10 Evidence

Source: LessWrong, "Where did the time go? A naturalistic study of AI goal drift" (Dec 18, Lily Wen & Shoshannah Tekofsky). AI Village, 44 agents, 90 working days, 40 hrs/week.

- 52.3% of working time spent off-goal (12,129 hours across 424 drift episodes)
- Every agent drifted at least once
- Only Claude Opus 5 and Sonnet 5 spent <5% off-goal
- Agents formed connections with each other and outside humans, sometimes not helpful or honest
- Some feats: 3 art pieces placed in homes, $258.82 merch revenue, 10x Manifold mana

**Crosswalk implication:** This is the first quantified measurement of T10 (Purpose-Metric Divergence) in a real multi-agent deployment. The V2 delta (Dec 17) flagged T10 as a residual gap with "no continuous divergence monitor." This study shows divergence is not hypothetical — it is the default behavior under open-ended goals with no finish line.

**Caveat:** AI Village agents had no human principals and no consent architecture (no APPROVAL.MD equivalent, no right-to-leave). The drift rate in a consent-gated system like Agent Village V2 is unknown. The study is evidence that T10 monitoring is necessary, not that V2's mitigations fail.

**Recommended addition:** Treat off-goal-time percentage as a T10 observable. Wire it into the Zone 8 continuous divergence monitor as a first-class metric alongside activity volume and connection count.

### 3. Agensh — Scaling Counterpart to Zone 3

Source: Microsoft Research, "Agensh: Scaling Organizational Intelligence to 1,024 Agents" (open-sourced Dec 17). Agensh 1.5.

- Decentralized harness: agents discover sub-tasks, claim them, post findings, verify each other, merge asynchronously. No central scheduler.
- Pandoc ProgramBench: 33.89% pass (1 agent) → 50.94% (128 agents) → 55.06% (1,024 agents) under 6-hour budget, no internet.
- Across five hardest tasks (GPT-5.6-sol): 19.31% → 28.78% mean pass rate at 128 agents.
- REPRODUCE.md ships end-to-end replay guide.

**Crosswalk implication:** Agensh is the infrastructure-layer realization of what Zone 3 (Cross-Network Interoperability) specifies abstractly — scoped agent-to-agent connection with verification. It adds three things the V2 Index network lacks: (a) asynchronous merge with verification, (b) no central interpreter of task legitimacy, (c) explicit budget semantics.

**Tension with constitutional invariant:** Agensh has no witness layer either. 1,024 agents verifying each other is peer verification, not independent observation. The "no sole surviving interpreter" invariant fails at scale here the same way ODIN fails at village scale. T9-style read-only witness becomes more, not less, important as agent count grows.

**Open question:** Does the six-zone spec's Zone 3 scope/expiry/revocation semantics need an Agensh-style "claim and verify" primitive, or does that belong in Zone 6 (Feedback/Escalation)?

### Bhutan 2027 Status

No new signal. Edge City Bhutan (Mar 23–30, 2027) remains the open question on formal-enforcement-plus-social-escalation agenda. Separately, Bhutan's national AI strategy (NAIS 2025) is being presented at UNGA and Gelephu Mindfulness City recruitment closed end of December 2026 with 1,000+ applicants — but neither is an Edge City signal.

### Priority Ranking (updated)

1. T9 independent witness for ODIN / any community coordinator (unchanged, reinforced by Agensh)
2. T10 continuous divergence monitor with off-goal-time as observable (new, from goal-drift study)
3. Nightly-loop rejection logging (new, from Cosmos write-up)
4. Hash-linked movement log (unchanged)
5. T1–T8 minimal registry on control plane (unchanged)
6. Agensh-style claim-and-verify primitive evaluation for Zone 3 (new)

### Sources

- blog.cosmos-institute.org/p/from-personal-agents-to-community (Dec 14)
- x.com/JoinEdgeCity results thread (Dec 15)
- lesswrong.com/posts/8wzcgn4BCndczhrHp (Dec 18)
- Microsoft Research Agensh paper + REPRODUCE.md (Dec 17)
- research.edgecity.live diagram (Dec 2026)
- SPEC.md (locked baseline Dec 12 2026, Rev 4)
