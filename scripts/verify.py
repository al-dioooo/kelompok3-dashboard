"""Check that site/data/recomputed.js still reproduces the deck's key numbers.

Run from the project root after build_data.py:  .venv/bin/python -I scripts/verify.py
Exits non-zero on the first failed assertion.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
raw = (ROOT / "site" / "data" / "recomputed.js").read_text(encoding="utf-8")
data = json.loads(raw.removeprefix("window.RECOMPUTED = ").rstrip().removesuffix(";"))

# The cleaning funnel must end on the deck's 1.021.254 clean rows.
assert [s["rows"] for s in data["funnel"]][0] == 1_067_371, "raw row count changed"
assert data["funnel"][-1]["rows"] == 1_021_254, "clean row count no longer matches the deck"

# Every chart series the dashboard draws must be present and complete.
assert len(data["monthly"]["tahun1"]) == len(data["monthly"]["tahun2"]) == 12
assert len(data["orders_by_weekday"]["orders"]) == 7
assert len(data["cohort"]["kohort_des_2009"]) == len(data["cohort"]["pelanggan_baru"]) == 12
assert len(data["lorenz"]["y"]) == 101 and data["lorenz"]["y"][-1] == 1.0
assert len(data["weekly_sep_nov_2011"]["revenue"]) == 13

# Headline numbers that must match the deck exactly.
must_match = {
    "Tahun-1 net revenue", "Tahun-2 net revenue", "Tahun-1 order", "Tahun-2 order",
    "Tahun-1 pelanggan aktif", "Tahun-2 pelanggan aktif", "Revenue Nov 2011",
    "Koefisien Gini", "Pelanggan hilang", "Pelanggan baru", "Perubahan net revenue Tahun-1 → Tahun-2",
}
status = {c["metric"]: c["status"] for c in data["checks"]}
missing = must_match - status.keys()
assert not missing, f"checks missing: {sorted(missing)}"
broken = sorted(m for m in must_match if status[m] != "sama")
assert not broken, f"no longer match the deck: {broken}"

# deck.js (HTML dashboard) must be generated from deck.json (shared with Streamlit).
sys.path.insert(0, str(Path(__file__).resolve().parent))
from build_deck_js import render  # noqa: E402

deck_js = (ROOT / "site" / "data" / "deck.js").read_text(encoding="utf-8")
assert deck_js == render(), "site/data/deck.js is stale: run scripts/build_deck_js.py"

# The Streamlit filter data (dashboard/explore.json) must agree with the deck's KPIs
# for "Semua negara", and every period's country rows must add up to its total.
explore = json.loads((ROOT / "dashboard" / "explore.json").read_text(encoding="utf-8"))
deck_kpi = {"Tahun-1": (9.16, 19_743, 4_239, 476, 2.6), "Tahun-2": (9.33, 18_957, 4_293, 508, 3.1)}
for period, (net_jt, orders, customers, aov, cancel) in deck_kpi.items():
    k = explore["cells"][period]["Semua negara"]["kpi"]
    got = (round(k["net"] / 1e6, 2), k["orders"], k["customers"], round(k["aov"]), round(k["cancel_rate"] * 100, 1))
    assert got == (net_jt, orders, customers, aov, cancel), f"{period} KPI {got} != deck {(net_jt, orders, customers, aov, cancel)}"
for period in explore["periods"]:
    total = explore["cells"][period]["Semua negara"]["kpi"]["net"]
    by_country = sum(r["net"] for r in explore["countries"][period])
    assert abs(total - by_country) < 0.01, f"{period}: countries add up to {by_country}, total is {total}"
    uk = explore["cells"][period]["Inggris"]["kpi"]["net"]
    non_uk = explore["cells"][period]["Luar Inggris"]["kpi"]["net"]
    assert abs(uk + non_uk - total) < 0.01, f"{period}: UK + luar Inggris != total"

same = sum(s == "sama" for s in status.values())
assert same >= 38, f"only {same} of {len(status)} deck numbers reproduce (expected at least 38)"
print(f"OK: {same} of {len(status)} deck numbers reproduce; funnel ends at 1.021.254 rows")
sys.exit(0)
