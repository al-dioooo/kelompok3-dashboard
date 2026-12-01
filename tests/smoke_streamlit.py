"""Headless smoke test for the Streamlit dashboard (no browser needed).

Run from the project root:  .venv/bin/python -I tests/smoke_streamlit.py
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from streamlit.testing.v1 import AppTest  # noqa: E402

TABS = ["Masalah", "Data", "Descriptive", "Diagnostic", "Predictive", "Prescriptive", "Dampak", "Cek data"]


def s_star(app: AppTest) -> str:
    return next(m for m in app.metric if m.label == "Service level optimal s*").value


at = AppTest.from_file(str(ROOT / "streamlit_app.py"), default_timeout=60).run()
assert not at.exception, [e.value for e in at.exception]

# All eight tabs, all 22 charts.
assert [t.label for t in at.tabs] == TABS, [t.label for t in at.tabs]
n_charts = len(at.get("plotly_chart"))
assert n_charts == 22, f"expected 22 charts, found {n_charts}"

# Newsvendor simulator starts at the deck's 73%, follows the sliders, and resets.
assert s_star(at) == "73%", s_star(at)
at.slider(key="cu").set_value(0.5)
at.slider(key="co").set_value(0.5)
at.run()
assert s_star(at) == "50%", s_star(at)
next(b for b in at.button if b.label == "Kembalikan ke nilai deck").click().run()
assert s_star(at) == "73%" and at.slider(key="cu").value == 0.45, (s_star(at), at.slider(key="cu").value)
assert not at.exception, [e.value for e in at.exception]

# The Cek data filter keeps only the rows that differ from the deck.
at.toggle[0].set_value(True).run()
assert not at.exception, [e.value for e in at.exception]

print(f"OK: 8 tabs, {n_charts} charts, simulator 73% → 50% → 73%")
