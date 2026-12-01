"""Cek data: the deck's printed numbers against the same numbers recomputed from the raw UCI file."""
import pandas as pd
import streamlit as st

from dashboard import ui
from dashboard.data import load_recomputed

R = load_recomputed()
checks = R["checks"]
same = sum(c["status"] == "sama" for c in checks)
ui.page_header("Cek data", f"{same} dari {len(checks)} angka deck sama persis dengan hasil hitung ulang dari file UCI")

cols = st.columns(3, gap="small")
ui.kpi(cols[0], "rows", "Baris bersih", "1.021.254", None, help="Dari 1.067.371 baris mentah, sama persis dengan deck.")
ui.kpi(cols[1], "same", "Angka deck yang sama persis", f"{same} dari {len(checks)}", None)
ui.kpi(cols[2], "diff", "Selisih kecil", str(len(checks) - same), None, help="Lihat baris berstatus 'selisih' di tabel.")

with ui.panel("checks", "Deck vs dihitung ulang", "Data UCI + deck", False):
    only_diff = st.toggle("Tampilkan hanya yang selisih", value=False)
    rows = [c for c in checks if not only_diff or c["status"] != "sama"]
    ui.table(pd.DataFrame({"Metrik": [c["metric"] for c in rows], "Deck": [c["deck"] for c in rows],
                           "Dihitung ulang": [c["recomputed"] for c in rows], "Status": [c["status"] for c in rows],
                           "Catatan": [c.get("note", "") for c in rows]}), height=min(38 * len(rows) + 40, 640))

st.caption("Definisi agar cocok dengan deck: revenue net = Quantity × Price termasuk pembatalan (invoice “C”); Tahun-1 = Des 2009 – Nov 2010, "
           "Tahun-2 = Des 2010 – Nov 2011; produk dihitung per StockCode huruf besar; jam order = baris terakhir invoice; minggu = Senin–Minggu. "
           "Angka model (forecast, churn, CLV, optimasi) tidak dilatih ulang.")
