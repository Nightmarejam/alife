# Seasons experiment — design spec

*2026-07. Origin (Jonathan): "what were our ancestors' first concerns when life was still forming?
Weather and seasons, the balance of the universe." Cyclical environmental adaptation — dormancy,
hoarding, circannual timing, migration — is a near-primordial evolutionary problem, older than
predators. This experiment tests how a population learns to ride the cycle.*

## Why it is NOT the wave (the whole point)
| | Wave (exp3) | Season (this) |
|---|---|---|
| shape | spatial, discrete, localized, **instant-lethal** | global, gradual, whole-world, **sub-lethal drain** |
| survive by | shield / flee / predict the front | **build a reserve, downregulate metabolism, time reproduction, migrate** |
| adaptation | acute/reflexive | chronic/strategic |
Different toolkit → not a redo. It probes a distinct class of adaptation.

## The mechanic (cheap — the thermal machinery already exists)
Today `apply_thermal_drain = (cell_light/255) * THERMAL_DRAIN_RATE` (rate 0.2, constant).
**Season = oscillate the rate over a cycle:** `rate(t) = 0.2 * season_factor(t)`, where
`season_factor` swings between `1-amp` (summer, low drain) and `1+amp` (winter, high drain) over
`period` ticks. Use a **triangle wave** (piecewise-linear ramp up/down) — no transcendental, fully
deterministic, and a clean "ideal → harsh → ideal" transition. (sin would also work — gauss proved
transcendentals are bit-exact here — but triangle is simpler.) Defaults to sketch: amp≈0.8,
period≈2000 → winter drains ~9× summer. Add `season_amp`, `season_period` as sim params; the
harness (or apply_thermal_drain) applies the factor. Constant-rate (amp=0) = today's behavior →
base hash unaffected.

## Adaptations it could select (all already expressible in the genome)
- **Reserve / hoarding** — accumulate energy toward the cap (255) in summer to survive winter.
  (Energy already banks; reproduction-timing gates it.)
- **Metabolic downregulation / torpor** — the REGULATE ops already apply a `cost_modifier`; ops
  that cut costs when energy is low = evolved torpor. Watch the regulate-op distribution.
- **Phenological timing** — reproduce when energy is high → naturally concentrates in summer.
  Emergent phenology; measure repro-timing vs season phase.
- **Migration** — MOVE toward milder cells (if a spatial thermal gradient exists; the light
  gradient already makes edges cooler → edges = winter refuge).

## Arms / conditions
1. **Baseline seasonal (no floor).** Does the population survive seasonal cycling? What evolves —
   regulation, timing, reserves? Multi-seed. (Does it boom-bust with the cycle, or stabilize?)
2. **★ Floor vs no-floor under seasons (the civic test).** Does an energy floor (rescue in winter)
   raise survival? This is the most policy-relevant run we can do — *"build reserves in the good
   time to survive the lean time" IS the floor.* Directly tests the topsoil/agriculture theme.
3. **Diversity vs convergence under cycles (completes the V3 story).** V3 showed reaction-diversity
   is FATAL under a *constant* lethal threat. Seasons are the *cyclical/shifting* case where the
   civic-floor result predicts diversity HELPS (a reserve of strategies for when conditions swing).
   Run diverse-strategy vs uniform under seasons → does diversity now win? If yes, the diversify-vs-
   converge principle is nailed empirically (converge under constant threat, diversify under cycles).
4. **(v2, advanced) Anticipatory seasons.** For the *cognitive* test, agents need to sense the
   seasonal phase + predict the downturn (analogous to wave_arrival_times, but for the cycle — a
   "season clock"). Then: does foresight-of-the-cycle emerge (prepare BEFORE winter)? Extends the
   confirmed `anticipation` word to *strategic* (vs reflexive) anticipation.

## Readouts
Population trajectory vs season phase (boom-bust? stable?); regulate-op distribution (torpor
selected?); mean energy just before winter (hoarding?); reproduction timing vs phase (phenology?);
extinction rate across seeds; floor arm: survival + winter-trough depth (floor vs no-floor).

## Candidate words (tiers earned only by multi-seed reproduction)
*seasonal-reserve / hoarding*, *metabolic-downregulation (torpor)*, *phenological-timing*,
*seasonal-floor* (floor→survival under cycles), *diversify-under-cycles* (the complement to V3).

## Connection to the whole project
- Completes the **diversify-vs-converge** principle (V3 = constant→converge; seasons = cyclical→
  diversify).
- The **floor under seasons** is the sharpest civic-floor test — reserves-for-lean-times is the floor.
- Extends **anticipation** from reflexive (wave) to strategic (prepare-for-winter).
- Grounds Jonathan's **topsoil/boom-bust** concern in a runnable model.

## Success / graduation
A candidate word graduates when its adaptation appears **reproducibly across ≥3 seeds** with a
deterministic receipt (same bar as the floor + anticipation). Honest negatives count: if seasons
just trivially track (no interesting strategy), that's a real result too.

## Build order (low → high cost)
1. Oscillating thermal (triangle factor) + base-hash check (amp=0 unchanged). ✅ **DONE** (see below)
2. Baseline seasonal run + readouts (regulate dist, energy-before-winter, repro-timing). ✅ **DONE**
3. Floor vs no-floor seasonal arm. ✅ **DONE** (see below)
4. Diversity-vs-convergence arm. ✅ **DONE** (see below)
5. (v2) season-clock sensing + anticipatory-seasons.

---

## Step 1 results (2026-07, `seasons` mode) — mechanic built + first observations
Mechanic: `world.seasonal_drain()` = `season_amp * (1 − |2·phase − 1|)` (triangle, 0 at midsummer →
`amp` at deep winter) added into `apply_thermal_drain`; `amp=0` ⇒ untouched (base `run` hash still
`a2bb005395f79766`, pop `2f59d3550af7cf2f`). Run mode `seasons <seed> <ticks>` (env `AMP`, `PERIOD`),
no waves, 8-bucket phase profile over the final 4 years. Founding pop 100, period 2000.

**Finding 1 — a survival phase-transition (~amp 1.2–1.5).** Winter amplitude vs survival across 6
seeds {42,1,7,123,999,2026}:
| amp | deep-winter net/tick | outcome across 6 seeds |
|----|----|----|
| 1   | ≈ +3 (still positive) | **6/6 survive** (final 478–890), stable |
| 1.5 | ≈ +2.5 | knife-edge: 2 healthy, 2 collapse-to-1, 1 extinct, 1 ok |
| 2   | ≈ +2 | mostly collapse: 2 healthy, 2 →1, 2 extinct |
| 3–5 | ≤ +2 w/ depletion | collapse / extinction |
The population rides a *gentle* cycle indefinitely but a harsh winter tips it past a threshold into
runaway collapse (often to a single survivor or extinction). The threshold is sharp and seed-sensitive
right at the edge — a genuine **resilience limit**, and it hands Step 3 its exact test regime.

**Finding 2 — robust metabolic-thrift selection (NOT active torpor).** Where populations survive, the
winning REGULATE op is almost always from the cheap set — `low-cut`(1, the real −1 cost-cutter), `crit-cut`(5),
or `none`(0) — not a costly always-pay regulator. `REGULATE_COSTS=[0,0,1,1,1,0,1,2]`: ops 2/3/4/6 burn
1/tick and op 7 (`adaptive`) burns 2/tick *every tick*. Selection keeps them rare or removes them under the
chronic winter squeeze, with one exception in these seeds (see the correction below). **Counterintuitive core result:** the intuitive "torpor" op (7 `adaptive`, cuts −1 when low)
gets *eliminated* because its 2/tick base cost outweighs its discount — cheap **inaction/thrift** beats
costly **active downregulation**. At amp 1 the genuine cost-cutter `low-cut` co-dominates with the
zero-cost ops (seed 42: low-cut 465 / crit-cut 417; seed 999: low-cut 874). *Which* zero-cost op wins is
drift; the *cheapness* is selected. Refines the candidate word: **torpor only pays if the regulation
itself is nearly free.**

*Correction 2026-12-31:* this finding said "always" and "never", and left op 2 (`burst`, 1/tick) out of the
costly ops. In a re-run of the same six seeds, the survival outcomes came back as recorded, and a cheap op won in
10 of the 11 populations that stayed above one agent. The exception is seed 7 at amp 1, where `burst` ended as
the largest group (420 of 841, against 399 for `low-cut`). `adaptive` never held more than 2 agents.

**Finding 3 — cycle shows in energy, not (yet) in headcount.** At the survivable amp the population
pins to carrying capacity (~880, flat across phases); the season reads as a mild mean-energy dip in deep
winter (~250→235, ≈6%). A *population*-level boom-bust only appears at the collapse-prone amplitudes.
→ Tension for Step 2/3: to see a headcount cycle without courting extinction, either lower the carrying
cap (so winter culls show) or run at the knife-edge amp *with the floor* — which is precisely the
Step-3 hypothesis: **does an energy floor convert chaotic-collapse (amp 1.5–2) into robust survival?**
That is now the sharpest civic-floor test we can run, with the amplitude pre-located.

---

## Step 2 results (2026-07) — baseline polish: the population BUFFERS the season
Added carrying-capacity knobs (`density_onset` via `CAP`, `density_div` via `DIV`; both default to the
base 150/5 → other modes bit-identical) to try to expose a *headcount* cycle, plus a cycle-summary
readout (energy swing, headcount swing, repro-timing ratio).

**Core finding — buffering, not tracking.** At *every* survivable parameter regime the steady-state
headcount is **flat** (density-limited: any winter gap refills instantly), and the season instead shows
up **internally**:
- **Energy cycle** — tunable and clean. amp 1 → 6% swing (250→235); **amp 4 / period 300 → 49% swing
  (233→119)**, a near-2× sinusoidal trace across the year. This is the "visible cycle," just in energy,
  not bodies.
- **Metabolic-thrift selection** — robust (from Step 1): costly always-pay regulators purged; survivors
  carry cheap regulators (crit-cut/low-cut/none).
- **Repro timing is NOT phenology (honest negative).** At carrying capacity, births are winter
  *replacement* (they track deaths opening slots), so they cluster in the cold half — the opposite of
  adaptive summer breeding. Confounded by the density cap; a clean phenology test needs a below-capacity
  regime or a repro-*request* (intent) metric. Not claimed.

**No stable headcount cycle exists — the system is bistable.** Buffered-flat (survives) OR runaway
collapse (extinct). Large headcount swings appear only in the startup transient or right at the collapse
edge — there is no stable large-amplitude population cycle in between. Trying to force one by cranking
amplitude just trips the collapse. (This matches real seasonal species: stable numbers via stored
reserves + birth timing, not an annual crash.)

**Knife-edge regime located for the floor arm.** `amp 4 / period 300`, default cap, is a clean 50/50
across 6 seeds: **survive {42, 123, 2026}, extinct {1, 7, 999}**. That is the floor arm's test bed —
*does an energy floor convert the 3 collapse seeds into survivors (→ 6/6), and does it do so without
killing the metabolic-thrift signal?* (Slow-season alt: `amp 2 / period 2000`, also knife-edge.)

Run: `AMP=4 PERIOD=300 alife-core seasons <seed> 20000`.

---

## Step 3 results (2026-07) — the floor arm: a BOUNDARY on the civic-floor word (honest partial-negative)
Wired the UCF floor into `seasons` (env `FLOOR=<energy>`, rescues a dying agent to that energy).
Swept floor strength across **16 seeds** in two independent season shapes.

**Sharp winter (amp 4 / period 300), survivors / 16 | mean surviving pop:**
| floor | none | 20 | 40 | 60 | 80 | 120 |
|---|---|---|---|---|---|---|
| survivors | 11 | 8 | 12 | 10 | 12 | **15** |
| mean pop | 840 | 751 | 739 | 565 | 559 | 725 |

**Slow season (amp 2 / period 2000), survivors / 16 | mean surviving pop:**
| floor | none | 30 | 60 | 120 |
|---|---|---|---|---|
| survivors | 11 | 12 | 9 | **15** |
| mean pop | 501 | 780 | 475 | 921 |

**Conclusion (regime-robust).** Under seasonal/cyclical pressure the floor is **not** the clean win it was
under acute directional shocks:
- **Moderate floors (20–80) give no detectable survival benefit** — 8–12/16 in both regimes, against an
  11/16 baseline. All but one are within ±2 (about one binomial standard deviation); floor 20 in sharp winter
  is 3 below. *(Wording corrected 2026-12-31: this said "all within ±2". The table is unchanged.)*
- **Only the maximal floor (120 = `REPRODUCTION_THRESHOLD`) reliably helps** — 15/16 in *both* regimes
  independently (combined 22/32 → 30/32, a real effect). But rescuing to full breeding energy essentially
  **abolishes winter mortality** — that's deleting the lean season, not riding it out.
- **Sharp-winter–specific mechanism:** moderate floors *lower* mean pop (840→559) — a food **overshoot**
  (floor keeps a large weak crowd alive → depletes the larder → harder crash; seed 1 hit 74k births).
  In slow seasons the floor inflates pop without catastrophe → the overshoot is sharp-winter-specific,
  but the survival-null is general.

**What it earns:** not a new confirmed word — a **boundary on `seasonal-floor` / the civic-floor word.**
*The floor's benefit is context-dependent: it protects against adversity that REMOVES variation
(directional shock → preserve the diversity reserve, confirmed), but is marginal-to-harmful against
adversity that STARVES A CROWD (cyclical drain → feeds overshoot).* Directly grounds the topsoil/boom-bust
concern: a naive lean-season safety net can worsen the bust. Candidate word `seasonal-floor` is **refuted
as a clean positive**; the honest artifact is the boundary.

Runs: `FLOOR=<e> AMP=<a> PERIOD=<p> alife-core seasons <seed> <ticks>`; sweeps in `/tmp/floor_sweep.sh`,
`/tmp/floor_slow.sh`.

---

## Step 4 results (2026-07) — direction-flipping cycle: cycles CONVERGE, they don't diversify
Added `FLIP` arm: the favored trait-group flips every half-period (env `FLIP=1`, penalty `DIRP`,
reusing the directional-penalty machinery). Split on a **cost-neutral locus** (`dir_locus`, set to sense
slot 0; default stays 7=regulate so `dmech`/`ucf` are bit-identical — base hash `a2bb005395f79766`
verified) so the two strategies aren't separated by metabolic cost. Prediction going in (from the
design): a flipping cycle should *reward diversity* (each group wins its half), completing the V3 story.

**It does the opposite — the cycle CONVERGES.**
- **No floor → monoculture, in most runs.** Pure periodic flips collapsed to one group (share 0%) in the runs
  recorded here, whose seeds and count were not written down (see the re-run note below). The intrinsically-stronger strategy wins (no locus is truly neutral — sense ops still
  differ in foraging), and a strong-enough flip to overcome that (dirp 3) is simply *lethal* over a
  half-cycle → extinction.
- **Floor preserves a reserve, but it is NOT load-bearing.** A mild flip (dirp 1) + `FLOOR=30` holds a
  ~5% minority of the disfavored group alive across the cycle (period 400–800) where no-floor converges —
  consistent with the confirmed `diversity-reserve`. **But** the share sits *flat at ~5%*, it does not
  oscillate: the reserve never rises to dominance in its favored half (a 5% group can't take over a
  400–800-tick half against the intrinsic asymmetry). Preserved, not firing.

**Unified read of the whole seasons experiment — CONVERGENCE is the attractor under cyclical pressure.**
Intensity cycle (Steps 1-3) → converge on the all-weather cheap strategy. Direction-flip cycle (Step 4)
→ converge on the stronger strategy; a floor preserves a reserve but doesn't make it load-bearing.
This *refines* diversify-vs-converge with a candidate governing variable — **predictability / niche
structure:**
> A **predictable cycle** rewards a single robust/adaptive strategy → *converge*. Diversity becomes
> load-bearing only under an **abrupt, unpredictable shift that opens a genuine new niche** — which is
> exactly what the confirmed `dmech` result had (regime flip **+ food relocation** giving the reserve a
> real advantage), and what the pure penalty-flip here lacks.

*Re-run note 2026-12-31:* this section said the collapse happens "at every period and penalty tested". A
re-run at period 800 (`FLIP=1 AMP=0 PERIOD=800 DIRP=1|2|3 alife-core seasons <seed> 20000`, 14 seeds: 42, 1, 7,
123, 999, 2026, 100, 2024, 5, 2, 3, 4, 6, 8) left 31 of 42 populations alive. Of those, 27 ended with one group at
95% or more, and 4 kept both groups (seed 100 at `DIRP` 1 and 3, seed 5 at 2, seed 6 at 1). Convergence is the
usual outcome, not a universal one. Other periods were not re-run.

Status: **honest partial-negative / boundary**, not a new confirmed word. The naive "diversify under
cycles" prediction is **refuted for smooth periodic flips**; the artifact is the convergence result +
the predictability hypothesis (itself untested — would need random-vs-periodic flips and a
niche-structured regime to confirm).

Runs: `FLIP=1 DIRP=<d> AMP=<a> PERIOD=<p> [FLOOR=<e>] alife-core seasons <seed> <ticks>`.
