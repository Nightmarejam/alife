#!/usr/bin/env python3
"""Run and judge the carrying-capacity and selection tests (see BASE_WORDS_TEST_PLAN.md).

The seeds, worlds and marks below were fixed before any counted seed was run.

  python3 scripts/base_words.py run capacity  <out.txt>   run every world, saving each line as it ends
  python3 scripts/base_words.py run selection <out.txt>   (run again to resume: finished worlds are skipped)
  python3 scripts/base_words.py judge capacity  <out.txt>
  python3 scripts/base_words.py judge selection <out.txt>

Build first: cd alife-core && cargo build --release
"""
from __future__ import annotations

import os
import re
import subprocess
import sys
import threading
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BINARY = ROOT / "alife-core/target/release/alife-core"
SEEDS = list(range(3001, 3013))
SPARE_SEEDS = [3013, 3014, 3015]  # selection only: a seed that dies before the trait is handed out
TICKS = 40000
PASS_AT, FAIL_AT = 10, 6  # of 12 seeds; 7 to 9 is unclear

WORLDS = {
    "capacity": [
        {"FOOD": "normal", "START": "50", "CROWD": "off"},
        {"FOOD": "normal", "START": "12000", "CROWD": "off"},
        {"FOOD": "half", "START": "50", "CROWD": "off"},
        {"FOOD": "normal", "START": "50", "CROWD": "on"},
        {"FOOD": "half", "START": "50", "CROWD": "on"},
    ],
    "selection": [
        {"TRAIT": "shield", "WAVES": "on"},
        {"TRAIT": "shield", "WAVES": "off"},
        {"TRAIT": "mark", "WAVES": "on"},
    ],
}
MODE = {"capacity": "capacity", "selection": "select"}


def parse(line: str) -> dict[str, str]:
    return dict(re.findall(r"(\w+)=(\S+)", line))


def key_of(row: dict[str, str]) -> tuple:
    return tuple(row.get(k) for k in ("seed", "food", "start", "crowd", "trait", "waves"))


def read_rows(path: Path) -> list[dict[str, str]]:
    if not path.exists():
        return []
    return [parse(x) for x in path.read_text().splitlines() if x.strip() and "DIED BEFORE" not in x]


def early_deaths(path: Path) -> set[int]:
    if not path.exists():
        return set()
    return {int(parse(x)["seed"]) for x in path.read_text().splitlines() if "DIED BEFORE" in x}


def run(test: str, out: Path) -> None:
    out.parent.mkdir(parents=True, exist_ok=True)
    lock = threading.Lock()

    def one(job: tuple[int, dict[str, str]]) -> None:
        seed, env = job
        cmd = [str(BINARY), MODE[test], str(seed), str(TICKS)]
        line = subprocess.run(cmd, env={"PATH": os.environ["PATH"], **env}, check=True,
                              capture_output=True, text=True).stdout.strip()
        with lock, out.open("a") as f:
            f.write(line + "\n")

    seeds, spares = list(SEEDS), list(SPARE_SEEDS)
    while True:
        done = {key_of(r) for r in read_rows(out)}
        dead = early_deaths(out)
        for s in [s for s in seeds if s in dead]:  # only the selection mode can report this
            seeds.remove(s)
            seeds.append(spares.pop(0))
        # every seed's first world before any seed's second, so a stopped run stays balanced
        jobs = [(s, w) for w in WORLDS[test] for s in seeds if s not in dead and
                key_of({"seed": str(s), **{k.lower(): v for k, v in w.items()}}) not in done]
        if not jobs:
            break
        with ThreadPoolExecutor(os.cpu_count() or 1) as pool:
            list(pool.map(one, jobs))
    out.write_text("\n".join(sorted(out.read_text().splitlines())) + "\n")


def verdict(count: int) -> str:
    return "PASS" if count >= PASS_AT else "FAIL" if count <= FAIL_AT else "UNCLEAR"


def judge_capacity(rows: list[dict[str, str]]) -> dict:
    w = {(r["seed"], r["food"], r["start"], r["crowd"]): r for r in rows}
    seeds = sorted({r["seed"] for r in rows})
    table, yes, rule_sets_level = [], 0, 0
    for s in seeds:
        a, b, c = w[s, "normal", "50", "off"], w[s, "normal", "12000", "off"], w[s, "half", "50", "off"]
        la, lb, lc = (float(r["mean_q4"]) for r in (a, b, c))
        settles = all(int(r["low"]) > 0 and abs(float(r["mean_q4"]) - float(r["mean_q3"])) <= 0.10 * float(r["mean_q3"])
                      for r in (a, b, c))
        start_ok = la > 0 and lb > 0 and abs(la - lb) <= 0.15 * max(la, lb)
        food_ok = la > 0 and 0.30 <= lc / la <= 0.70
        ok = settles and start_ok and food_ok
        yes += ok
        ld, le = (float(w[s, f, "50", "on"]["mean_q4"]) for f in ("normal", "half"))
        keeps = ld > 0 and le / ld >= 0.90
        rule_sets_level += keeps
        table.append(dict(seed=s, normal=la, big_start=lb, half_food=lc, settles=settles, start_ok=start_ok,
                          food_ok=food_ok, yes=ok, rule_on_normal=ld, rule_on_half=le, rule_sets_level=keeps))
    return dict(seeds=len(seeds), yes=yes, verdict=verdict(yes), rule_sets_level=rule_sets_level, table=table)


def judge_selection(rows: list[dict[str, str]]) -> dict:
    kinds = {("shield", "on"): "shield+waves", ("shield", "off"): "shield, no waves", ("mark", "on"): "mark+waves"}
    wins = dict.fromkeys(kinds.values(), 0)
    died = dict.fromkeys(kinds.values(), 0)
    helped, table = 0, []
    for r in sorted(rows, key=lambda r: (r["trait"], r["waves"], r["seed"]), reverse=True):
        kind = kinds[r["trait"], r["waves"]]
        dead = int(r["final"]) == 0
        win = not dead and float(r["share"]) > 0.75
        died[kind] += dead
        wins[kind] += win
        if kind == "shield+waves":
            hc, kc, ho, ko = (int(r[k]) for k in ("hits_carriers", "killed_carriers", "hits_others", "killed_others"))
            helped += hc > 0 and ho > 0 and kc / hc < ko / ho
        table.append(dict(world=kind, seed=r["seed"], share=float(r["share"]), died_out=dead, win=win, final=int(r["final"])))
    n = wins["shield+waves"]
    controls_ok = all(v <= 8 for k, v in wins.items() if k != "shield+waves")
    if any(v >= 3 for v in died.values()) or helped < 10:
        v = "UNCLEAR"  # these two cases come first, whatever the count
    elif n >= PASS_AT:
        v = "PASS" if controls_ok else "UNCLEAR"
    else:
        v = verdict(n)
    return dict(seeds=len({r["seed"] for r in rows}), wins=wins, died_out=died, trait_helped=helped, verdict=v, table=table)


def main() -> int:
    if len(sys.argv) != 4 or sys.argv[1] not in ("run", "judge") or sys.argv[2] not in WORLDS:
        print(__doc__)
        return 2
    action, test, path = sys.argv[1], sys.argv[2], Path(sys.argv[3])
    if action == "run":
        run(test, path)
        return 0
    rows = read_rows(path)
    want = len(SEEDS) * len(WORLDS[test])
    if len(rows) != want:
        print(f"not finished: {len(rows)} of {want} worlds")
        return 1
    res = (judge_capacity if test == "capacity" else judge_selection)(rows)
    for row in res.pop("table"):
        print("  ".join(f"{k}={v}" for k, v in row.items()))
    print(test, res)
    return 0


if __name__ == "__main__":
    sys.exit(main())
