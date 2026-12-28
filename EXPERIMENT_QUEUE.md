# ALife experiment queue

*2026-07. What we can actually run in the sandbox (→ confirmed words for the FAITHH/Constella
nomenclature), vs. what's banked for a proper lab. Focus here; bank the rest.*

## 📍 RESUME POINT — stable state as of 2026-07-08
*Read this first to continue cold. Everything below is committed; the tree is clean.*

**Determinism anchor (never breaks):** base `run` `state_hash a2bb005395f79766`, `pop`
`population_hash 2f59d3550af7cf2f`. Every experiment knob (seasons amp/period/cap/div, flip, floor,
dir_locus) defaults to base-identical — verify these two hashes after any core change.

**Words banked so far:**
- **#1 `civic-floor`** — CONFIRMED (floor→resilience; dignity-vs-diversity split; targeted floor fires
  the reserve). **+ NEW boundary (seasons Step 3):** the floor is *context-dependent* — marginal-to-
  harmful under cyclical drain (feeds overshoot); helps only vs adversity that *removes variation*.
- **#2 `anticipation`** — CONFIRMED conditionally (5/5 under GLOBAL waves; refuted under local waves;
  episodic). See `CONSTELLA_TO_EXPERIMENTS.md`.
- **`metabolic-thrift`** — NEW refinement (seasons Step 1): cyclical stress selects *cheap* regulation;
  the active-"torpor" op is purged for costing more than it saves.
- **`metronome-vs-reprieve`** — **REFUTED as general** (B1 pulse test, `SYNTHESIS.md`): under a *global*
  stressor, timing-variance monotonically HURTS (periodic 11 > inter 6 > random 5 /14) — the effect's
  sign *reverses* with population structure. Bounded to *differential* stress only.
- **`unpredictability is structure-dependent`** — NEW asserted principle (B1 + flip crux): variance helps
  only when a differentially-exposed *reservoir* survives each bout; uniform stress → variance only hurts.
  Sub-finding *regularity-buffers-uniform-stress* is clean (14-seed monotonic).
- **`targeted-floor` → stable-adaptive regime** — CONFIRMED (B2, Rust 10-seed, reproduces Python Exp 9):
  a floor preserving only MINORITY strategies keeps an adaptive adversary from specializing (adapt LOW,
  survives 8/10). Reconfirms `unconditional-floor → stasis` (adapt maxes 1.50 in 10/10 — life-support)
  and `no-floor → gamble` (extinct 3/10). First entry in the WORD SCHEMA (see CONSTELLA_TO_EXPERIMENTS.md).
- **`niche-maintains-diversity`** — CONFIRMED (C4, Rust 8-seed; the amphiphile kernel): a persistent spatial
  niche with INDEPENDENT per-zone capacity maintains diversity that a uniform world converges away (split
  6/8 both-defenses vs uniform 0/8). Closes the diversify-vs-converge arc + the predictability law's
  diversity half: diversification needs a *place for the reserve to live*, not just unpredictability.
- **`transmission-trades-diversity`** — CONFIRMED (C3, Rust 10-seed; resolves Exp 8's 2/4): cultural
  transmission / precedent-following is *bounded & double-edged* — survival is a hump-with-cliff (moderate
  0.005→10/10 via coordinated dodging; high 0.05→0/10) while diversity collapses monotonically (7.1→0).
  Trades the diversity reserve for coordination speed. Feeds `civic_tome.md`: precedent must be bounded.
- **`reintegration-over-exclusion`** — CONFIRMED (C2, Rust 10-seed; first agent-vs-agent test): harm must be
  addressed (none survives 1/10) and RESTORATIVE (repair+rehabilitate+keep) beats PUNITIVE (exclude)
  decisively — restorative 10/10 pop 836 diversity 32.7 vs punitive 7/10 pop 350 diversity 12.4. Advantage
  scales with recurrence. Realigned onto the real `Penumbra_Accord.md` (restorative justice) after an AUDIT
  catch. Activated the dormant `toxin` op. See ledger + AUDIT.md.
- **`adaptation-speed-limit`** — CONFIRMED (C1, Rust 12-seed ratio grid, reproduces Exp 5): collapse under
  an adaptive adversary is set by the adversary/agent speed **ratio**, not absolute resources — the
  survival threshold `RISE` scales with agent mutation rate. Feeds Astris decay-rate. See ledger.
- **`entrainment`** — CONFIRMED (B3, Rust 8-seed): an endogenous clock locks to an exogenous periodic
  rhythm and TRACKS it (100% period-lock, 15/16 at P=40/60). Phase alignment is nurture-dominant
  (calibration 0.64→0.97) + nature adds on top (heritable phase →1.02) = *always both, in a ratio*.
  Boundary: fails when the rhythm is optional (long period/gentle economy → no selection). Grounds the
  nature/nurture framing; extends `anticipation` (reflexive → rhythmic). See CONSTELLA_TO_EXPERIMENTS.md.
- **`founding-diversity` (load-bearing)** — CONFIRMED (B4, Rust 10-seed, reproduces Python Exp 8b):
  diverse-founded + targeted floor survives 8/10 (adapt low); mono-founded + same floor only 5/10 (adapt
  high — predator specializes despite the floor). Diversity must be present at founding; a floor
  preserves a reserve but can't reliably create one late. Boundary: occasionally bootstraps (not strictly
  required). Pairs with `targeted-floor` (floor = maintenance, founding diversity = the substrate).
- **The predictability law** (`SYNTHESIS.md`, tier *asserted*): spine **supported** (shifting pressure →
  floor pays, now shown for cyclical flips too — floor took survival to 14/14 in every arm); the specific
  *monotonic* crux **refuted** for survival (→ metronome-vs-reprieve). Diversity half still **untested**
  (no symmetric genome locus available — genome is 3-bit).

**Experiments COMPLETE (closed, documented):**
- **exp3 anticipation** (V1 local / V2 global / V3 open reactions) → `CONSTELLA_TO_EXPERIMENTS.md`.
- **Seasons** (Steps 1–4) → `SEASONS_EXPERIMENT_SPEC.md`. Net finding: **convergence is the attractor
  under *predictable* cyclical pressure** (both intensity- and direction-flip cycles converge). Open
  hypothesis it raised: *predictability/niche-structure* is the governing variable for diversify-vs-
  converge (untested).

**~~The ONE clean unbuilt experiment (best resume target)~~ — ✅ CLOSED by C4 (`niche-maintains-diversity`
confirmed); no longer a resume target (corrected 2026-12-28). Original design note, kept for the record:**
*interface → diversity.* Add wet/dry
**zones** (a persistent spatial boundary that sweeps with the tide) to the Step-4 flip, and test
whether a persistent interface *rescues the diversity the uniform flip destroyed* — closing Step 4's
negative. Design + honest scope in `research-notes/bio-acoustics/interface-molecules-and-the-cycle-as-
organizer.md` (the deeper amphiphile/self-assembly part is banked as beyond-tool, do NOT build it).

**Everything speculative → `research-notes/`** (the holding pen), tier-tagged. Do not let it leak into
confirmed reasoning.

**To continue (corrected 2026-12-28):** every teed-up batch is finished. Batch B1–B4 ✅ COMPLETE
(metronome→structure-dependence, targeted-floor, entrainment, founding-diversity) and Batch C1–C4 ✅ COMPLETE
(adaptation-speed-limit, reintegration-over-exclusion, transmission-trades-diversity,
niche-maintains-diversity). Both Constella word-sync PRs (#62, #63) merged. **Nothing is queued.** What comes
after this is Jonathan's choice from the 🏦 BANKED list below and `ROADMAP.md`'s "Banked bigger projects" —
no experiment is selected here.

---

## ✅ DONE (run as B1 — REFUTED as general; heading corrected 2026-12-28): confirm `metronome-vs-reprieve`
*From the crux run (`SYNTHESIS.md`): a predictable *relentless* stressor was deadlier than a random one
of equal mean intensity, and the sign flipped with intensity. Candidate word — needs its own clean
confirmation, on a design that removes the crux run's caveats.*

- **Claim:** for a stressor harsh enough that a *continuous bout* is lethal but *intermittent* exposure
  is survivable, **higher-variance (random) timing yields higher survival than periodic timing at equal
  mean intensity** — and this **reverses at mild intensity**. I.e. predictability's survival effect is
  **non-monotonic in stressor intensity** (mild → random worse; harsh → random better).
- **Clean design (kills the caveats):** drop the directional groups entirely — test a **single global
  pulsed stressor** (a "drought/frost" pulse: thermal drain = `L` when ON, 0 when OFF), fixed **duty
  cycle**, no genome-group asymmetry. Two timing regimes at matched duty + mean bout length:
  **PERIODIC** (regular on/off) vs **RANDOM** (geometric on/off), plus one **intermediate-variance**
  arm to show monotonicity in variance. Sweep intensity `L` × timing, ≥12 seeds.
- **Receipt (what confirms it):** `survival(random) − survival(periodic)` **crosses zero** as `L` rises
  (negative at mild `L`, positive at harsh `L`), reproducibly across seeds. Bonus: survival rises
  monotonically with interval-variance at harsh `L`.
- **Null / refutation:** no sign-flip (random uniformly ≥ or ≤ periodic) → it's a plain variance effect,
  not the intensity-dependent `metronome-vs-reprieve` mechanism → candidate refuted.
- **Build cost:** small — add a pulsed-drain mode to `seasons` (drain `L` when on; periodic vs random
  on/off via the existing `flip_rng`). No new core mechanics; base hash stays `a2bb005395f79766`.
- **If confirmed:** first clean **word #3** since `anticipation` — and a non-obvious one (regularity of
  adversity, not just its amount, sets lethality).

---

## 🎯 BATCH B1–B4 — ✅ COMPLETE (toward the 20-confirmed-words goal) — set up 2026-07-08 (heading corrected 2026-12-28)
*A coherent set aimed at earning confirmed words that map to Constella mechanics (so each success
flows straight into the evidence bridge). Run in this order — cost rises, and B2/B4 share the
threshold-floor build. Each lists: hypothesis · candidate word · Constella mechanic it feeds · receipt.*

**B1 — `metronome-vs-reprieve` confirmation.** ✅ **DONE (refuted-but-bounded).** Global pulse, 14 seeds:
timing-variance monotonically *hurt* survival (periodic 11 > inter 6 > random 5) — no harsh-side
crossover. The effect is **structure-dependent** (needs a differentially-exposed reservoir); refuted for
uniform stress. Yielded the asserted principle *unpredictability's value is structure-dependent* +
clean sub-finding *regularity-buffers-uniform-stress*. See `SYNTHESIS.md` B1. **→ B2 followed (✅ done; corrected 2026-12-28).**

**B2 — Targeted-floor direct test.** ✅ **DONE (CONFIRMED, Rust 10-seed).** Built the adaptive adversary +
diversity-maintenance floor; `targeted` uniquely holds the stable-adaptive regime (adapt LOW, survives
8/10) where `uncond` maxes adapt 1.50 (10/10, life-support/stasis) and `none` is a gamble (extinct 3/10).
Reproduces Python Exp 9 in bit-exact Rust → **word `targeted-floor` confirmed**; feeds UCF. First
word-schema entry. See CONSTELLA_TO_EXPERIMENTS.md. **→ B4 followed, reusing this floor code (✅ done;
corrected 2026-12-28).**

**B3 — `entrainment` / rhythm-lock.** ✅ **DONE (CONFIRMED — result at the end of this entry; status
corrected 2026-12-28).** *First attempt, kept for the record (mechanic built, needed redesign — no clean
result at that stage):* Built the `b3` mode: endogenous clock (period = `genome[3]`), periodic strike, `CALIB` flag for
the nature(endogenous) vs nurture(calibrated) arms. **Honest diagnosis — a real design tension, not a
tuning miss:** a strike weak enough to survive is *tankable* (energy recovers ~5·P between strikes → prep
never selects); a strike lethal enough to select *kills newborns* (born at random phase → die at first
strike before they can entrain) → collapse. No damage level cleanly selects entrainment with a
damage-avoidance design. It *did* show the framing's core: **pure NATURE (endogenous clock) can't hold
entrainment** — phase drifts across generations (nurture/calibration is needed to re-align). **Redesign
(since carried out — see DONE below; corrected 2026-12-28):** (a) make the periodic event a **RESOURCE pulse to harvest** — prepared agents gain,
missing it lowers fitness *gradually* (no lethality, no newborn massacre → clean gradient selection);
and/or (b) **inherit phase** (`child.clock = parent.clock`) so entrained lineages stay aligned. · word:
`entrainment` (candidate, unearned) · feeds: **Civic Tome**.
  ✅ **DONE (CONFIRMED, 2026-07-09, Rust 8-seed).** The resource-harvest redesign worked: internal period
  locks to the environment and tracks it (100% at P=40/60, 15/16). Nature/nurture gradient robust
  (neither 0.64 < nature 0.84 < nurture 0.97 < both 1.02 harvest/agent/pulse). Boundary: fails when the
  rhythm is optional (P≥80). **Word `entrainment` confirmed** — third schema entry. **→ BATCH B1–B4
  COMPLETE.**

**B4 — `founding-diversity`.** ✅ **DONE (CONFIRMED, Rust 10-seed, reproduces Exp 8b).** diverse+targeted
survives 8/10 (adapt low) vs mono+targeted 5/10 (adapt high — predator specializes despite the floor).
Founding diversity is load-bearing; the floor maintains a reserve but can't reliably create one late
(boundary: occasionally bootstraps). **Word `founding-diversity` confirmed**; feeds "Diversity Before
Crisis". See CONSTELLA_TO_EXPERIMENTS.md. **→ B3 followed (entrainment, standalone build — ✅ done;
corrected 2026-12-28).**

*Banked out of this batch (return later): interface→diversity (needs neutral-tag redesign),
cultural-transmission re-test, Penumbra dissolution mechanic.* *(2026-12-28: interface→diversity and the
cultural-transmission re-test were since run as C4 and C3 — both ✅ done.)*

---

## 🎯 BATCH C1–C4 — ✅ COMPLETE (toward 20) — set up 2026-07-09 (heading corrected 2026-12-28)
*Strategy: **reuse the B2 adaptive adversary** (built) to cheaply mine two un-covered Constella
mechanisms — Astris and Penumbra — then take on two fresh builds. Each: hypothesis · candidate word ·
Constella mechanic · receipt · cost. Order = cheapest/most-likely-to-confirm first.*

**C1 — `adaptation-speed-limit` (Astris/Auctor · reproduces Exp 5).** ✅ **DONE (CONFIRMED, Rust 12-seed
ratio grid).** Survival falls with adversary `RISE` (10/14→6/14 above ≈0.015) AND rises with agent `MUT`;
the ~50%-survival threshold `RISE` **scales with `MUT`** (0.5→0.01, 1.0→0.02, 2.0→0.05) → collapse is the
adversary/agent speed **ratio**, not the absolute rate. Added a tunable `MUT` (mut_scale; base hash
preserved). **Word `adaptation-speed-limit` confirmed** → feeds `tokens_astris_auctor.md`. See
CONSTELLA_TO_EXPERIMENTS.md. **→ C2 followed (✅ done; corrected 2026-12-28).**

**C2 — Penumbra restorative justice.** ✅ **DONE (CONFIRMED, Rust 10-seed).** *Realigned* from
`strategic-dissolution` (which didn't match the doc) to the real `Penumbra_Accord.md` mechanism after an
AUDIT survey. First agent-vs-agent experiment (`pen` mode, activated dormant `toxin`): none 1/10 (harm
fatal if ignored) < punitive 7/10 (pop 350, div 12.4) < **restorative 10/10 (pop 836, div 32.7)**. **Word
`reintegration-over-exclusion` confirmed** → feeds `Penumbra_Accord.md`. **→ C3 (cultural-transmission) followed
(✅ done; corrected 2026-12-28).** *(Original strategic-dissolution/Exp 7 re-banked as a crisis-response finding, not
Penumbra.)*

**C3 — cultural transmission.** ✅ **DONE (CONFIRMED nuanced, Rust 10-seed).** Added `TRANSMIT` to b2
(horizontal copying of the best defense). **Double-edged & rate-dependent** — survival hump-with-cliff
(0.005→10/10 coordinated dodge; 0.05→0/10), diversity monotonically traded away (7.1→0). **Word
`transmission-trades-diversity` confirmed**; *resolves Exp 8's 2/4* (rate-dependent). Grounded on Civic
Tome Precedents → "precedent must be bounded." See CONSTELLA_TO_EXPERIMENTS.md. **→ C4
(interface→diversity, the amphiphile kernel — hardest) followed (✅ done; corrected 2026-12-28).**

**C4 — `interface → diversity` (the amphiphile kernel).** ✅ **DONE (CONFIRMED — result at the end of this
entry; status corrected 2026-12-28).** *First design, kept for the record (banked — honest negative +
diagnosis):* Built `iface` mode: two spatial zones (left favors shield, right favors flee),
mismatch pays `PEN` drain/tick; `ZONES=split` vs `uniform`. **Result: split does NOT maintain diversity** —
one defense floods *both* zones (seed-dependent winner: shield on 42/1, flee on 7/123/999), and it holds
even at near-lethal `PEN=100`. **Diagnosis (Gause's competitive-exclusion principle):** a *penalty-defined*
zone is not a real niche — the numerically-dominant strategy invades the refuge via reproduction spillover
+ drift faster than the penalty culls it. **Redesign:** coexistence needs true **resource
partitioning** — independent per-zone capacity. ✅ **DONE (CONFIRMED, Rust 8-seed).** The fix was to remove
the shared GLOBAL density cap (`DENS` high) so each zone is food-limited independently — then SPLIT
maintains both defenses (6/8, 100% sorted) where UNIFORM converges (0/8). **Word `niche-maintains-diversity`
confirmed** → closes the diversify-vs-converge arc + the predictability law's diversity half. **→ BATCH
C1–C4 COMPLETE.** See CONSTELLA_TO_EXPERIMENTS.md.

*Deferred: diversity-reserve v7 (largely covered by B4/`founding-diversity`); Astris funded-floor variants;
Penumbra gamer-lifecycle (transitional-scaffolding).*

---

## ✅ RUN IN ALIFE (the sandbox — deterministic, bit-exact, reproducible)

1. ~~**exp3 — anticipation emergence.**~~ ✅ **DONE** — earned **`anticipation`** as confirmed word #2
   (conditional on global pressure; V1 local refuted the "89.2%", V2 global confirmed 5/5, V3 mapped
   the open reaction repertoire). Full log in `CONSTELLA_TO_EXPERIMENTS.md`. Seasons (Steps 1–4) also
   complete — see the RESUME POINT above.

2. **Evolution-as-entrainment (from the consolidated seeds — chronobiology-anchored).** Does a
   *periodic* environment select for traits that phase-lock with its rhythm (lower energy cost,
   higher fitness)? exp3's wave-anticipation is a special case; generalize it (light/dark, seasonal,
   tidal rhythms). Candidate word: **`entrainment`** / `rhythm-lock`. ✅ **DONE as B3 —
   `entrainment` confirmed** (status corrected 2026-12-28; this was the follow-on to exp3).

3. **The Constella civic cluster (the original goal — some already confirmed).**
   - ✅ **Civic floor** (confirmed word #1): floor→resilience, dignity-vs-diversity split,
     targeted-floor-fires-reserve, accountability-must-throttle-growth-not-survival.
   - **Diversity-reserve v7** — open frontier: does *founding diversity* (stop seeding a
     monoculture) let the targeted floor reach the stable-adaptive regime? *(2026-12-28: not queued —
     see the Deferred note under Batch C1–C4: largely covered by B4/`founding-diversity`.)*
   - **Penumbra** — does a conflict-resolution mechanic beat pure suppression? (design-only → test)
     ✅ **tested as C2** (status corrected 2026-12-28).
   - **Cultural transmission** (exp8, failed 2/4 in Python) — re-test in Rust, honestly.
     ✅ **re-tested as C3** (status corrected 2026-12-28).
   - **Astris/Auctor** — contribution↔accountability (funded floor / reproduction-throttle variants).
     *(2026-12-28: C1 ✅ done feeds Astris; the funded-floor variants sit in the Deferred note — not queued.)*

4. **Scale-invariant transfer (the method itself)** — testable *within* sandbox scales for specific
   mechanisms; candidate *methodological* word. Lower priority; do after 1–3 give it targets.

## 🏦 BANKED — needs a proper lab / hardware / field (do NOT sandbox these)
Recorded in `research-notes/`; here so we don't confuse them with sandbox work.

- **Cross-scale physics stubs** (already designed): atom-as-planet (spectroscopy, NIST/CERN),
  body-cosmos (MRI/anthropometrics — *numerology risk, pre-register*), breath-tidal (HRV, coastal).
- **Acoustic levitator** — buildable (~$50 hardware), but electronics, not ALife.
- **Coalescence / analog-horizons invariant-transfer** — fluid/optics sim or bench, not ALife.
- **Tectonic standing-waves** (InSAR geophysics), **bio-sonar / atmospheric echo** (human/field
  trials), **mitochondrial/Warburg** + **cymatic microbiome** (wet lab).
- **Consciousness-as-waveform** — contemplative/philosophy, not an experiment (the ALife emergence
  work is its materialist counterpart, not a test of it).

## Immediate focus
**(corrected 2026-12-28)** Nothing is queued. exp3 is ✅ done (see RUN IN ALIFE item 1) and every teed-up
batch (B1–B4, C1–C4) is finished. What comes after this is Jonathan's choice from the 🏦 BANKED list above
and `ROADMAP.md`'s "Banked bigger projects"; no experiment is selected here.
~~**Finish exp3 Stage 5.** The whole port was building to it; every piece is validated bit-exact.
It's the shortest path to your second confirmed word.~~
