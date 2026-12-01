"""Ringkasan: KPIs against Tahun-1, monthly revenue with the previous-year ghost, revenue by country."""
import pandas as pd
import streamlit as st

from dashboard import charts, ui
from dashboard.context import country_label, selection
from dashboard.fmt import change_pct, change_points, gbp, gbp_tick, month_label, nf, vs_prev

s = selection()
k, prev = s.cell["kpi"], (s.prev["kpi"] if s.prev else None)
m = s.cell["monthly"]
ui.page_header("Ringkasan", s.summary)

cols = st.columns(5, gap="small")
ui.kpi(cols[0], "net", "Net revenue", gbp(k["net"]), vs_prev(change_pct(k["net"], prev["net"])) if prev else None, m["net"],
       help="Penjualan dikurangi pembatalan, tanpa ongkir dan fee.")
ui.kpi(cols[1], "orders", "Order", nf(k["orders"]), vs_prev(change_pct(k["orders"], prev["orders"])) if prev else None, m["orders"],
       help="Invoice penjualan unik (tanpa invoice pembatalan).")
ui.kpi(cols[2], "customers", "Pelanggan aktif", nf(k["customers"]), vs_prev(change_pct(k["customers"], prev["customers"])) if prev else None,
       m["customers"], help="Customer ID unik yang membeli di periode ini.")
ui.kpi(cols[3], "aov", "Nilai per order", f"£{nf(k['aov'])}", vs_prev(change_pct(k["aov"], prev["aov"])) if prev else None, m["aov"],
       help="Penjualan kotor dibagi jumlah order.")
ui.kpi(cols[4], "cancel", "Cancellation", f"{nf(k['cancel_rate'] * 100, 1)}%",
       vs_prev(change_points(k["cancel_rate"], prev["cancel_rate"])) if prev else None, m["cancel_rate"], inverse=True,
       help="Nilai pembatalan dibagi penjualan kotor.")

left, right = st.columns([2, 1], gap="medium")
with left:
    with ui.panel("monthly", "Net revenue per bulan", "Data UCI", True,
                  "Garis abu-abu = Tahun-1, bulan yang sama." if s.prev else None):
        both = s.period == "Keduanya"
        x = [month_label(p, with_year=both) for p in m["labels"]]
        top = max(m["net"] + (s.prev["monthly"]["net"] if s.prev else []))
        step = 200_000 if top > 600_000 else 50_000 if top > 150_000 else 10_000
        ticks = [v for v in range(0, int(top) + step, step)]
        fig = charts.line_ghost(x, m["net"], [gbp(v) for v in m["net"]], s.period,
                                ghost=s.prev["monthly"]["net"] if s.prev else None,
                                ghost_hover=[gbp(v) for v in s.prev["monthly"]["net"]] if s.prev else None,
                                height=320, ticks=(ticks, [gbp_tick(v) for v in ticks]))
        ui.chart(fig, "monthly")
        rows = {"Bulan": [month_label(p, True) for p in m["labels"]], s.period: m["net"]}
        if s.prev:
            rows["Tahun-1"] = s.prev["monthly"]["net"]
        with st.expander("Lihat data"):
            ui.table(pd.DataFrame(rows), {c: (lambda v: gbp(v)) for c in rows if c != "Bulan"})

countries = pd.DataFrame(s.explore["countries"][s.period])
countries["share"] = countries["net"] / countries["net"].sum()
countries["aov"] = countries["net"] / countries["orders"].where(countries["orders"] > 0)


def selected(name: str) -> bool:
    if s.group == "Semua negara":
        return True
    if s.group == "Inggris":
        return name == "United Kingdom"
    if s.group == "Luar Inggris":
        return name != "United Kingdom"
    return name == s.group


with right:
    with ui.panel("countries", "Net revenue per negara", "Data UCI", True, "Sepuluh terbesar. Biru tua = negara dalam filter."):
        top10 = countries.head(10)
        names = [country_label(c) for c in top10["country"]]
        fig = charts.hbar(names, list(top10["net"]), [gbp(v) for v in top10["net"]],
                          [ui.C["blue"] if selected(c) else ui.C["blue_soft"] for c in top10["country"]],
                          xrange=[0, top10["net"].max() * 1.32])
        ui.chart(fig, "countries")

with ui.panel("country-table", "Semua negara", "Data UCI", True, f"{len(countries)} negara di {s.period}. Klik judul kolom untuk mengurutkan."):
    view = pd.DataFrame({"Negara": [country_label(c) for c in countries["country"]], "Net revenue": countries["net"],
                         "Porsi": countries["share"], "Order": countries["orders"], "Pelanggan": countries["customers"],
                         "Net per order": countries["aov"]})
    ui.table(view, {"Net revenue": gbp, "Porsi": lambda v: f"{nf(v * 100, 1)}%", "Order": nf, "Pelanggan": nf,
                    "Net per order": lambda v: f"£{nf(v)}"}, height=320)
