"""Generate site/data/deck.js (for the HTML dashboard) from site/data/deck.json.

deck.json is the single source of the numbers printed in the Kelompok 3 pitch deck;
both the HTML and the Streamlit dashboards read from it. Edit deck.json, then run:
    python3 -I scripts/build_deck_js.py
"""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "site" / "data" / "deck.json"
OUT = ROOT / "site" / "data" / "deck.js"

HEADER = (
    "// GENERATED from site/data/deck.json by scripts/build_deck_js.py. Do not edit by hand.\n"
    "// Every value is copied from the printed text of the Kelompok 3 pitch deck;\n"
    "// the slide for each block is listed under _slides.\n"
)


def render() -> str:
    data = json.loads(SRC.read_text(encoding="utf-8"))
    return HEADER + "window.DECK = " + json.dumps(data, ensure_ascii=False, indent=2) + ";\n"


if __name__ == "__main__":
    OUT.write_text(render(), encoding="utf-8")
    print("wrote", OUT)
