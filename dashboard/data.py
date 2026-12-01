"""Load the dashboard's data files. Every number shown comes from one of these three."""
import json
from pathlib import Path

import streamlit as st

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "site" / "data"


@st.cache_data
def load_deck() -> dict:
    """Numbers printed in the pitch deck (site/data/deck.json, slide per block in _slides)."""
    return json.loads((DATA / "deck.json").read_text(encoding="utf-8"))


@st.cache_data
def load_recomputed() -> dict:
    """Figures recomputed from the raw UCI file by scripts/build_data.py (shared with the HTML site)."""
    raw = (DATA / "recomputed.js").read_text(encoding="utf-8")
    return json.loads(raw.removeprefix("window.RECOMPUTED = ").rstrip().removesuffix(";"))


@st.cache_data
def load_explore() -> dict:
    """Filter data recomputed from the UCI file for every Periode × Negara (scripts/build_data.py)."""
    return json.loads((ROOT / "dashboard" / "explore.json").read_text(encoding="utf-8"))
