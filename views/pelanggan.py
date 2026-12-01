"""Pelanggan: who stayed, who left, segments, concentration and markets (mostly deck and whole-dataset figures)."""
import pandas as pd
import streamlit as st

from dashboard import charts, ui
from dashboard.context import selection
from dashboard.data import load_deck, load_recomputed
from dashboard.fmt import change_pct, gbp_short, nf, parse_gbp, signed, vs_prev

s = selection()
D, R = load_deck(), load_recomputed()
k, prev = s.cell["kpi"], (s.prev["kpi"] if s.prev else None)
ui.page_header("Pelanggan", s.summary)
st.caption("Hanya **Pelanggan aktif** yang ikut filter. Angka lain di halaman ini dihitung untuk semua negara, Tahun-1 → Tahun-2.")

flow = {x["group"]: x for x in D["flow"]}
cols = st.columns(4, gap="small")
ui.kpi(cols[0], "active", "Pelanggan aktif", nf(k["customers"]),
       vs_prev(change_pct(k["customers"], prev["customers"])) if prev else None, s.cell["monthly"]["customers"])
ui.kpi(cols[1], "retention", "Retensi Tahun-1 → Tahun-2", "63,9%", None, help="2.708 dari 4.239 pelanggan Tahun-1 kembali (deck slide 07).")
ui.kpi(cols[2], "lost", "Pelanggan hilang", flow["Pelanggan hilang"]["customers"], "-£1,02 jt",
       help="Pelanggan Tahun-1 yang tidak membeli di Tahun-2, dan net revenue Tahun-1 mereka (deck slide 07, sama persis dengan data).")
ui.kpi(cols[3], "new", "Pelanggan baru", flow["Pelanggan baru"]["customers"], "+£1,40 jt",
       help="Pelanggan yang pertama membeli di Tahun-2, dan net revenue mereka (deck slide 07, sama persis dengan data).")

left, right = st.columns(2, gap="medium")
with left, ui.panel("bridge", "Dari mana perubahan revenue Tahun-1 → Tahun-2", "Deck slide 07", False,
                    "Dekomposisi LMDI. Total: £9,16 jt → £9,33 jt (+£174,8 rb)."):
    br = D["bridge"]
    fig = charts.hbar([x["factor"] for x in br], [x["value"] for x in br], [x["label"] for x in br],
                      [ui.C["neg"] if x["value"] < 0 else ui.C["pos"] for x in br], xrange=[-470, 660])
    ui.chart(fig, "bridge")
with right, ui.panel("flow", "Arus pelanggan ber-ID", "Deck slide 07", False,
                     "Dari 2.708 pelanggan yang bertahan, hanya 1.116 yang belanja lebih banyak."):
    fl = D["flow"]
    fig = charts.hbar([f'{x["group"]} ({x["customers"]})' for x in fl], [x["value"] for x in fl], [x["label"] for x in fl],
                      [ui.C["neg"] if x["value"] < 0 else ui.C["pos"] for x in fl], xrange=[-1500, 2450])
    ui.chart(fig, "flow")

seg = D["segments"]
names = [x["name"] for x in seg]
left, right = st.columns(2, gap="medium")
with left, ui.panel("segments", "Porsi pelanggan vs porsi revenue per segmen", "Deck slide 08", False, "K-Means (Spark MLlib), k = 4."):
    fig = charts.grouped(names, [("% pelanggan", [x["pctCust"] for x in seg], ui.C["blue_soft"], [f'{x["pctCust"]}%' for x in seg]),
                                 ("% revenue", [x["pctRev"] for x in seg], ui.C["blue"], [f'{x["pctRev"]}%' for x in seg])], height=270)
    ui.chart(fig, "segments")
with right, ui.panel("lorenz", "Konsentrasi revenue per pelanggan", "Data UCI", False, "Gini 0,74; 10% pelanggan teratas memegang 63% revenue."):
    L = R["lorenz"]
    ui.chart(charts.lorenz(L["x"], [v * 100 for v in L["y"]], height=270), "lorenz")

with ui.panel("segment-table", "Profil segmen dan aksi", "Deck slide 08 & 11", False):
    clv = {c["segment"]: c for c in D["clv"]}
    ui.table(pd.DataFrame({
        "Segmen": names, "Pelanggan": [int(x["customers"].replace(".", "")) for x in seg],
        "Recency (hari)": [int(x["recency"].split()[0]) for x in seg], "Frekuensi": [int(x["freq"].rstrip("×")) for x in seg],
        "Nilai median (£)": [int(x["median"].lstrip("£").replace(".", "")) for x in seg],
        "P(beli 90 hari)": [int(x["p90"].rstrip("%")) / 100 for x in seg], "CLV 52 minggu": [parse_gbp(clv[n]["total"]) for n in names],
        "Aksi utama": [x["action"] for x in seg]}),
        {"Pelanggan": nf, "Nilai median (£)": lambda v: f"£{nf(v)}", "P(beli 90 hari)": lambda v: f"{nf(v * 100)}%", "Frekuensi": lambda v: f"{v}×", "CLV 52 minggu": gbp_short})

g = D["gravity"]
left, right = st.columns(2, gap="medium")
with left, ui.panel("cohort", "Retensi kohort · % kembali di bulan ke-N", "Data UCI", False,
                    "Deck mencetak 34% untuk kohort Des 2009 di B12; data UCI memberi 38% (lihat Cek data)."):
    co = R["cohort"]
    fig = charts.lines(co["labels"], [("kohort Des 2009", co["kohort_des_2009"], ui.C["ink_line"], [f"{nf(v, 0)}%" for v in co["kohort_des_2009"]]),
                                      ("pelanggan baru", co["pelanggan_baru"], ui.C["blue"], [f"{nf(v, 0)}%" for v in co["pelanggan_baru"]])],
                       height=300, yrange=[0, 60], suffix="%")
    ui.chart(fig, "cohort")
with right, ui.panel("gravity", "Pelanggan per negara: aktual vs gravity model", "Deck slide 09", False,
                     "R² 0,55, n = 36 negara. Di bawah prediksi = pasar yang belum tergarap."):
    cs = g["countries"]
    ui.chart(charts.dumbbell([x["name"] for x in cs], [x["actual"] for x in cs], [x["predicted"] for x in cs], height=300), "gravity")

with ui.panel("factors", "Faktor eksternal yang diuji", "Deck slide 09", False):
    rows = [(x["name"], signed(x["value"]), "elastisitas gravity model, signifikan (p ≤ 0,02)") for x in g["coef"]]
    rows += [("Kurs EUR/GBP", "r = 0,04", "tidak signifikan (p = 0,84)"),
             ("Minggu bank holiday", "−19%", "revenue vs minggu sekitarnya; toko tutup di 17 dari 17 bank holiday"),
             ("Tier harga grosir", "32 vs 6", "median qty per baris di £2,55 vs £2,95 (White Hanging Heart)")]
    ui.table(pd.DataFrame(rows, columns=["Faktor", "Nilai", "Keterangan"]))
