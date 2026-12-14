# Living Twin — Visual Identity Spec

**Status:** Draft baseline (2026-12-14). Image generation unavailable; this spec is text-only and ready to hand to asset generation when available.
**Companion:** `LIVING-TWIN-TRIGGER-SCHEMA.md`

---

## 1. Design Intent

A fusion of three registers, without copying any franchise:

- **Dune** — environmental scale, the property as a living system embedded in landscape.
- **Blade Runner** — technological atmosphere, layered translucent depth, neon against darkness.
- **Systems-engineering visualization** — precision, hierarchy, readable structure.

The result should read as serious infrastructure, not a consumer smart-home product.

---

## 2. Three Visual Worlds

### The Living World
A self-sustaining property surrounded by nature. Solar arrays, water systems, agriculture, and compute infrastructure rendered as physical, grounded forms. Warm light, earth tones, real texture.

### The Twin Layer
A translucent digital representation of the property. Object relationships as edges, live telemetry as flowing data. Glass and light — the property becomes readable as a graph without losing its physical referent.

### The Governance Layer
Consent boundaries, provenance records, authority hierarchy, and immutable history. Dense, archival, precise. This is the layer that proves the system is accountable.

### The Simulator
A miniature, inspectable ecosystem containing both physical and simulated assets. Scale-shifted — the whole property held in one view, assets togglable between real and modeled states.

---

## 3. Logo: The Living Circuit

Three integrated symbols:

- **The circle** — a living ecosystem.
- **The branching structure** — an interconnected object graph.
- **The central anchor** — human authority and control.

Must work as a small application icon and at research-paper / presentation scale.

### Direction 01 — Biometric Network
A living tree integrated with a circuit network. Emphasizes ecology and intelligence.

### Direction 02 — Sovereign Property
A geometric enclosure with a protected central node. Emphasizes governance and autonomy.

### Direction 03 — Living Planet
An orbital structure connecting physical and digital worlds. Emphasizes the complete digital twin.

### Recommendation: Combine 01 and 02
A living network inside a protected geometric boundary, with one unmistakable central anchor representing T1 human authority.

**Refinements:**
- Branching structure should be **asymmetric** — a network that leans, with weight pulling toward the anchor. Perfectly balanced trees read decorative; load-bearing asymmetry reads alive.
- Geometric boundary should be a **hexagon or octagon**, not a circle. Circles say nature; polygons say engineered enclosure. You want both, but the polygon carries the governance half of the message.

---

## 4. Identity System

### Wordmark
```
LIVING TWIN
PROPERTY-SCALE INTELLIGENCE · HUMAN-GOVERNED SYSTEMS
```

### Color Palette

| Role | Name | Hex |
|---|---|---|
| Background / field | Obsidian | `#101C22` |
| Primary accent | Living teal | `#397D78` |
| Authority / T1 mark | Solar gold | `#D5AD67` |
| Secondary / telemetry | Mist | `#B8D3D1` |

### Typography
- Modern geometric sans-serif for the wordmark, wide tracking.
- Monospaced type for technical labels (object IDs, trigger codes, provenance entries).

### Brand Personality
- Autonomous, but never sovereign.
- Intelligent, but accountable.
- Connected, but consent-based.
- Transparent about uncertainty.

---

## 5. Signature Visual: The T1 Invariant

The defining mark of the entire project. A central, physically distinct manual override surrounded by an intelligent digital environment.

**The message:**
> The system may observe. The system may recommend. The system may act within granted authority. But the human retains the final override.

### Rendering rules
- The T1 mark is rendered as a **single solid form in solar gold** against the obsidian field.
- The teal network and mist telemetry flow **around** it but **never through** it.
- Gold is the only element that cannot be rendered translucent. That contrast is the entire point.

### Cross-world consistency
The T1 mark stays constant in position and material while everything else shifts language:

- **Living World** — a physical switch or lever in the landscape.
- **Twin Layer** — the one opaque node in a field of glass.
- **Governance Layer** — the root of the provenance tree; the first entry everything else hangs from.
- **Simulator** — the one asset that cannot be toggled to simulated state.

Same symbol, four materials.

---

## 6. Motion Signature (described, not generated)

Even in static spec form, the identity carries a motion rule:

- Teal telemetry flows **toward the anchor** when consent is granted.
- Teal telemetry flows **away from the anchor** when consent is revoked.

This directional behavior makes the identity animatable later without redesign. Any future motion system — UI transitions, presentation sequences, live dashboard — inherits this rule.

---

## 7. Usage Hierarchy

### Primary (presentations, papers, headers)
Full tagline: *Intelligence that serves the living world.*

### Application icon / small scale
Wordmark only: **Living Twin**. Drop the tagline.

### Governance principle (footer / colophon, never headline)
> No automation without authority. No authority without accountability.

This reads as a legal standard — which is the correct register. It belongs in the colophon of documents and the footer of interfaces, not in marketing copy.

---

## 8. Open Items

- [ ] Generate logo asset set (01/02 hybrid) once image generation is available.
- [ ] Produce T1 invariant mark in isolation (gold on obsidian) as a standalone icon.
- [ ] Define dark-mode vs. print-mode palette variants (obsidian field may need a light counterpart for paper).
- [ ] Test wordmark legibility at 16px and 512px.
- [ ] Decide whether the Simulator world gets its own secondary palette or inherits the primary system.

---

## 9. Relationship to Schema

This identity system visualizes the concepts defined in `LIVING-TWIN-TRIGGER-SCHEMA.md`:

- The **T1 invariant** here is the T1 trigger in the schema — manual override, never revocable by automation.
- The **three worlds** map to schema layers: physical objects, digital twin state, governance metadata.
- The **motion signature** (toward/away on consent) corresponds to the federated consent flow and auto-revocation rules.
- The **Simulator** corresponds to the schema's open question about simulated objects and whether they receive T1 protection.
