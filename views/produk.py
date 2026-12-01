"""Produk & Musim: top products, seasonality and order timing for the selected Periode × Negara."""
import pandas as pd
import streamlit as st

from dashboard import charts, ui
from dashboard.context import selection
from dashboard.data import load_deck
from dashboard.fmt import WEEKDAYS_ID, change_pct, gbp, month_label, nf, vs_prev

s = selection()
D = load_deck()
k, prev = s.cell["kpi"], (s.prev["kpi"] if s.prev else None)
m = s.cell["monthly"]
ui.page_header("Produk & Musim", s.summary)


def season_index(monthly: dict) -> tuple[list[str], list[float]]:
    """Revenue per calendar month divided by the average month (the deck's definition, slide 06)."""
    by_month: dict[str, list[float]] = {}
    for label, value in zip(monthly["labels"], monthly["net"]):
        by_month.setdefault(label[5:], []).append(value)
    order = ["12"] + [f"{i:02d}" for i in range(1, 12)]
    avg = {mm: sum(v) / len(v) for mm, v in by_month.items()}
    mean = sum(avg.values()) / len(avg)
    return [month_label(f"2000-{mm}") for mm in order], [avg[mm] / mean if mean else 0 for mm in order]


peak_month = max(range(len(m["net"])), key=lambda i: m["net"][i])
hours = s.cell["orders_by_hour"]
peak_hour = max(range(24), key=lambda h: hours[h])
cols = st.columns(4, gap="small")
ui.kpi(cols[0], "products", "Produk terjual", nf(k["products"]), vs_prev(change_pct(k["products"], prev["products"])) if prev else None,
       m["products"], help="StockCode unik (huruf besar) yang terjual; garis = per bulan.")
ui.kpi(cols[1], "units", "Unit per order", nf(k["units_per_order"]), vs_prev(change_pct(k["units_per_order"], prev["units_per_order"])) if prev else None,
       m["units_per_order"], help="Total unit terjual dibagi jumlah order; garis = per bulan.")
ui.kpi(cols[2], "peak-month", f"Bulan tertinggi · {month_label(m['labels'][peak_month], full_year=True)}", gbp(m["net"][peak_month]),
       trend=m["net"], help="Net revenue bulan terbesar di periode ini; garis = net revenue per bulan.")
ui.kpi(cols[3], "peak-hour", f"Jam tersibuk · {peak_hour:02d}.00 UTC", f"{nf(hours[peak_hour])} order", trend=hours, chart_type="bar",
       help="Order pada jam tersibuk; batang = order per jam 00–23 UTC.")

left, right = st.columns(2, gap="medium")
for col, key, title, metric, fmt in ((left, "top-revenue", "10 produk dengan net revenue terbesar", "revenue", gbp),
                                     (right, "top-qty", "10 produk dengan unit terjual terbanyak", "qty", lambda v: f"{nf(v)} unit")):
    items = s.cell["top_revenue" if metric == "revenue" else "top_qty"]
    other = {x["code"] for x in s.cell["top_qty" if metric == "revenue" else "top_revenue"]}
    with col, ui.panel(key, title, "Data UCI", True, "Biru tua = juga masuk 10 besar di daftar sebelah."):
        names = [x["name"][:34] + ("…" if len(x["name"]) > 34 else "") for x in items]
        values = [x[metric] for x in items]
        fig = charts.hbar(names, values, [fmt(v) for v in values], [ui.C["blue"] if x["code"] in other else ui.C["blue_soft"] for x in items],
                          xrange=[0, max(values) * 1.35])
        ui.chart(fig, key)
        with st.expander("Lihat data"):
            ui.table(pd.DataFrame({"StockCode": [x["code"] for x in items], "Produk": [x["name"] for x in items],
                                   "Net revenue": [x["revenue"] for x in items], "Unit": [x["qty"] for x in items]}),
                     {"Net revenue": gbp, "Unit": nf})

a, b, c = st.columns([1.4, 1, 1], gap="medium")
with a, ui.panel("season", "Indeks musiman", "Data UCI", True, "1,0 = rata-rata bulan. Puncak belanja grosir Natal di Sep–Nov."):
    labels, idx = season_index(m)
    ghost = season_index(s.prev["monthly"])[1] if s.prev else None
    fig = charts.bar_ghost(labels, idx, [f"{nf(v, 2)}×" for v in idx], s.period, ghost=ghost,
                           ghost_hover=[f"{nf(v, 2)}×" for v in ghost] if ghost else None, height=260, ref=(1, "rata-rata"))
    fig.update_xaxes(tickangle=0)
    ui.chart(fig, "season")
with b, ui.panel("hours", "Order per jam (UTC)", "Data UCI", True, "Jam dari baris terakhir tiap invoice."):
    span = [h for h in range(24) if hours[h] or (s.prev and s.prev["orders_by_hour"][h])]
    lo, hi = min(span), max(span)
    xs = [f"{h:02d}" for h in range(lo, hi + 1)]
    cur = hours[lo:hi + 1]
    gh = s.prev["orders_by_hour"][lo:hi + 1] if s.prev else None
    ui.chart(charts.bar_ghost(xs, cur, [nf(v) for v in cur], s.period, ghost=gh, ghost_hover=[nf(v) for v in gh] if gh else None, height=260), "hours")
with c, ui.panel("weekdays", "Order per hari", "Data UCI", True, "Sabtu nyaris kosong: toko praktis tutup."):
    wd = s.cell["orders_by_weekday"]
    gh = s.prev["orders_by_weekday"] if s.prev else None
    ui.chart(charts.bar_ghost(WEEKDAYS_ID, wd, [nf(v) for v in wd], s.period, ghost=gh, ghost_hover=[nf(v) for v in gh] if gh else None, height=260), "weekdays")

with ui.panel("abc", "Konsentrasi produk (analisis ABC)", "Deck slide 05", False):
    abc = D["abc"]
    ui.table(pd.DataFrame({"Angka": [x["value"] for x in abc], "Keterangan": [x["text"] for x in abc]}))
