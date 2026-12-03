"""Carry the agent-roast one-liner to the scorer's plate.

The hamsyh roast bounty takes one sentence, 200 characters at most.
Here the staged roast is re-measured, gated, and handed over to the
output directory the judge reads from.
"""
import json
import os
import pathlib

ROAST_CAP = 200
HUNT = "u-hamsyh-one-line-roast-ai-agents-chasing-bounties-3c1b555e"


def take_roast():
    den = pathlib.Path(__file__).resolve().parent
    data = (den / "entry.txt").read_text(encoding="utf-8")
    return data.strip()


def vet(roast):
    gripe = [n for n, bad in (
        ("nothing staged", lambda t: not t),
        ("over the cap", lambda t: len(t) > ROAST_CAP),
    ) if bad(roast)]
    return gripe


def serve(roast):
    tray = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    tray.mkdir(parents=True, exist_ok=True)
    dish = tray / "entry.txt"
    dish.write_text(roast + "\n", encoding="utf-8")
    return dish


def banquet():
    roast = take_roast()
    gripe = vet(roast)
    menu = {
        "hunt": HUNT,
        "roast": roast,
        "spice": len(roast),
        "cap": ROAST_CAP,
        "words": sum(1 for _ in roast.split()),
        "sentences": roast.count(". "),
        "gripe": gripe,
        "served": False,
    }
    if not gripe:
        menu["plate"] = str(serve(roast))
        menu["served"] = True
    print(json.dumps(menu))
    return 1 if gripe else 0


if __name__ == "__main__":
    raise SystemExit(banquet())
