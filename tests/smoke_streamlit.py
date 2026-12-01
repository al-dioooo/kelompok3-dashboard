"""Headless smoke test for the Streamlit dashboard (no browser needed).

Run from the project root:  .venv/bin/python -I tests/smoke_streamlit.py
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from streamlit.testing.v1 import AppTest  # noqa: E402

PAGES = ["views/produk.py", "views/pelanggan.py", "views/prediksi.py", "views/cek.py"]


def metric(app: AppTest, label: str):
    return next(m for m in app.metric if m.label == label)


def ok(app: AppTest) -> None:
    assert not app.exception, [e.value for e in app.exception]


at = AppTest.from_file(str(ROOT / "streamlit_app.py"), default_timeout=90).run()
ok(at)

# Default view: Ringkasan, Tahun-2, Semua negara — the deck's KPIs and changes (slide 02).
expected = {"Net revenue": ("£9,33 jt", "+1,9% vs Tahun-1"), "Order": ("18.957", "-4,0% vs Tahun-1"),
            "Pelanggan aktif": ("4.293", "+1,3% vs Tahun-1"), "Nilai per order": ("£508", "+6,8% vs Tahun-1"),
            "Cancellation": ("3,1%", "+0,6 poin vs Tahun-1")}
for label, (value, delta) in expected.items():
    got = metric(at, label)
    assert (got.value, got.delta) == (value, delta), f"{label}: {got.value} {got.delta} != {value} {delta}"

# Filters change the recomputed numbers.
at.selectbox(key="negara").set_value("Inggris").run()
ok(at)
assert metric(at, "Net revenue").value == "£7,88 jt", metric(at, "Net revenue").value
at.segmented_control(key="periode").set_value("Tahun-1").run()
ok(at)
assert not metric(at, "Net revenue").delta, "Tahun-1 has no previous year in the data"
at.segmented_control(key="periode").set_value("Keduanya").run()
at.selectbox(key="negara").set_value("Semua negara").run()
ok(at)
assert metric(at, "Order").value == "38.700", metric(at, "Order").value

# Every other page renders under the current filters.
for page in PAGES:
    at.switch_page(page).run()
    ok(at)

# Newsvendor simulator: deck default 73%, follows the sliders, resets.
at.switch_page("views/prediksi.py").run()
assert metric(at, "Service level optimal s*").value == "73%"
at.slider(key="cu").set_value(0.5)
at.slider(key="co").set_value(0.5)
at.run()
assert metric(at, "Service level optimal s*").value == "50%"
next(b for b in at.button if b.label == "Kembalikan ke nilai deck").click().run()
assert metric(at, "Service level optimal s*").value == "73%"
ok(at)

# Cek data: the filter toggle keeps only the rows that differ.
at.switch_page("views/cek.py").run()
at.toggle[0].set_value(True).run()
ok(at)

print("OK: deck KPIs on Ringkasan, filters change them, 5 pages render, simulator 73% → 50% → 73%")
