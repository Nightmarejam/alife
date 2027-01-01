# Test plan: carrying-capacity and selection

*Written 2026-12-31, before any counted seed was run. The marks below don't change once results exist;
anything that goes differently is recorded with the results.*

`WORD_SCHEMA.md` lists both words as confirmed, but neither has a claim, a boundary or a receipt. This plan
gives each one a test that it can fail. The claims here are new wording, inferred from the repo's own notes.

- **Counted seeds:** 3001 to 3012 for both tests (the tier asks for at least 8).
- **Runner and judge:** `scripts/base_words.py`, with the same marks in code. `tests/test_base_words.py` checks
  that the judge can return pass, fail and unclear.
- **Receipts:** every world's output line is saved under `results/base-words/`.

## 1. carrying-capacity

**Claim:** in a steady world, the population settles at a level set by how much food there is, not by how many
creatures it started with.

**Why the base world can't show this:** `process_reproductions` raises the energy needed to reproduce by 1 for
every 5 agents past 150. Energy is capped at 255, so births stop at about 830 agents whatever the food supply.
The test therefore turns that rule off.

Twin worlds per seed, 40,000 ticks each, crowding rule off:

| world | command (seed 3001) |
|---|---|
| normal | `FOOD=normal START=50 CROWD=off alife-core capacity 3001 40000` |
| big start | `FOOD=normal START=12000 CROWD=off alife-core capacity 3001 40000` |
| half food | `FOOD=half START=50 CROWD=off alife-core capacity 3001 40000` |

The big start is 240 copies of the same 50 genomes. Half food keeps 10 of the 20 energy sources and refills the
ground between them half as often.

**Measure:** the level, which is the mean headcount over the last 10,000 ticks.

**A seed is a yes when all three hold:**

1. It settles: in all three worlds the level is within 10% of the mean of the 10,000 ticks before, and the
   population never dies out.
2. The start doesn't matter: normal and big start are within 15% of each other (difference over the larger).
3. Food does matter: half food is 30% to 70% of normal.

**Verdict:** 10 or more yes seeds of 12 is a pass, 6 or fewer is a fail, 7 to 9 is unclear.

**Extra check, no effect on the verdict:** the normal and half-food worlds again with `CROWD=on`. If half food
keeps 90% or more of the level in at least 10 seeds, the word's entry must say that the base world's level comes
from the crowding rule and not from food.

## 2. selection

**Claim:** when a trait helps creatures survive, it takes over the population because it helps, not by luck.

**Why Experiment 1 doesn't settle it:** it gives shield carriers a genome known to be viable and everyone else a
random one, so shields could spread for another reason.

One population of identical genomes grows for 5,000 ticks without waves. A random half then gets the trait, and
each twin world runs 40,000 more ticks:

| world | command (seed 3001) |
|---|---|
| shield, waves | `TRAIT=shield WAVES=on alife-core select 3001 40000` |
| shield, no waves | `TRAIT=shield WAVES=off alife-core select 3001 40000` |
| useless mark, waves | `TRAIT=mark WAVES=on alife-core select 3001 40000` |

Waves cross the whole world every 1,300 ticks. The mark sits in genome slot 4 (memory), which the base sim
ignores; nobody in that world starts with a shield.

**Measure:** the trait's share of the two starting types at the end. Over 75% is a win. A world that dies out is
not a win.

**Verdict, checked in this order:**

1. Unclear if any one kind of world dies out in 3 or more seeds, or if fewer than 10 seeds show carriers dying
   less often per wave contact than the others (then the shield didn't help, and the claim wasn't tested).
2. Pass if the shield wins in 10 or more of the 12 worlds with waves, and wins 8 or fewer in each of the other
   two kinds of world.
3. Fail if the shield wins in 6 or fewer of the worlds with waves.
4. Unclear otherwise.

If luck alone decided each world, 10 or more wins of 12 would happen about 2 times in 100.

A seed that dies out before the trait is handed out is replaced by the next of 3013, 3014, 3015.

## What each verdict does to the label

| verdict | tier |
|---|---|
| pass | stays confirmed, and gains a claim, holds-when, fails-when and receipt |
| unclear | candidate (the closest tier) |
| fail | refuted, kept in the roster with what happened instead |

## Trials already run (seeds 9001 to 9005, never counted)

The marks were written before the first trial, and the numbers needed to pass haven't changed since. Short
checks that the commands start are left out of this list.

- **capacity, 9001:** normal 31,934, big start 29,170, half food 14,508. Crowding rule on: 880 and 775.
- **select, first version (9001, 9002):** it kept the usual 3 in 10 stealth waves, which kill shielded agents
  too. One of two shield worlds died out, leaving nothing to measure. Stealth waves are now off for this test
  (`NOWARN=on` brings them back), so a pass only covers waves that agents can sense.
- **select, second version (9003):** the shield went from half to all. Everyone in the mark world was shielded
  then, so no wave killed anyone and luck had no chance to act. Nobody starts shielded in it now.
- **select, final mark world (9004):** the mark went from half to all, because a marked line gained a shield by
  mutation. One win therefore proves nothing, which is why the marks count wins over 12 seeds.
- The dying-out rules for "unclear" were added after the first version. They make a pass no easier.

## Reproduce

```bash
cd alife-core && cargo build --release && cd ..
python3 scripts/base_words.py run capacity results/base-words/capacity.txt
python3 scripts/base_words.py judge capacity results/base-words/capacity.txt
python3 scripts/base_words.py run selection results/base-words/selection.txt
python3 scripts/base_words.py judge selection results/base-words/selection.txt
```

Wave speeds use `cos`, `sin` and `ln`, so selection runs may differ slightly between platforms (see
`VALIDATION.md`). Each test is run on one machine.

---

# Results (2026-12-31)

Nothing above was changed after the first counted run, and the runs followed the plan. No seed needed replacing.

| word | verdict | count |
|---|---|---|
| carrying-capacity | **unclear**, now candidate | 8 of 12 seeds met every mark (10 needed) |
| selection | **pass**, stays confirmed | shield with waves 12 of 12; useless mark 7; shield without waves 0, but that world stood still (see below) |

**carrying-capacity.** In all 12 seeds the normal and big-start worlds settled and ended within 13% of each other.
Half food came to 47% to 55% of normal in 8 seeds. In the other 4 (3004, 3005, 3008 and 3010) the half-food
population never passed 84 agents and ended at 0 to 2. Of those, only 3004 also missed the settling mark, because
its population died out completely.

**Extra check.** With the crowding rule on, half food kept at least 90% of the level in 5 of 12 seeds. That is short
of 10, so the entry doesn't say that the rule alone sets the base world's level.

**selection.** Shield carriers died less often per wave contact in all 12 seeds. One population in the mark world
died out (3008), below the 3 that would have made the result unclear.

**A control that couldn't fail.** The shield without waves won 0 of 12, but that count says nothing about whether
shields spread without waves. At the split every one of these populations had 848 agents or more, above the 829 where
the crowding rule stops births, and with no waves nobody died either. In all 12 the headcount never changed, so the
share stayed at half. A rerun of seeds 3003 and 3007 with a counter added showed 0 births and 0 deaths after the
split. The marks and the verdict stand as published, but the check on luck comes from the mark world alone. A real
no-wave control would need the population to keep turning over.

**What this leaves open.** The half-food world was only started with 50 agents, so the test can't separate "half the
food supports about half as many" from "a small start can fail on half the food". A follow-up with a larger
half-food start would need its own marks and new seeds.
