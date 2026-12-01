"""Recompute, from the raw UCI file, the charts the Kelompok 3 deck draws without
printing values, and cross-check the deck's printed numbers.

Output: site/data/recomputed.js  (window.RECOMPUTED = {...}) for the dashboard.
Run from the project root:  .venv/bin/python -I scripts/build_data.py
"""
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from load import load  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "site" / "data" / "recomputed.js"

# Service / non-product codes, as listed in the data (deck slide 03 step "Pisahkan kode non-produk").
SERVICE_CODES = {"POST", "DOT", "M", "C2", "D", "CRUK", "BANK CHARGES", "AMAZONFEE", "ADJUST",
                 "ADJUST2", "PADS", "S", "B", "TEST001", "TEST002"}

checks = []  # rows for the cross-check table


ID_SEP = str.maketrans({",": ".", ".": ","})  # Indonesian number style: 1.067.371 and 9,16


def signed(v, unit, div, digits=0):
    return f"{'−' if v < 0 else '+'}£{abs(v) / div:,.{digits}f} {unit}"


def check(metric, deck, ours, fmt="{:,.0f}", note=""):
    ours_s = fmt.format(ours) if isinstance(ours, (int, float, np.integer, np.floating)) else str(ours)
    ours_s, note = ours_s.translate(ID_SEP), note.translate(ID_SEP)
    status = "sama" if ours_s == deck else "selisih"
    checks.append({"metric": metric, "deck": deck, "recomputed": ours_s, "status": status, "note": note})
    print(f"{metric:55s} deck {deck:>18s} | ours {ours_s:>18s} {status} {note}")


raw = load()
dedup = raw.drop_duplicates()
code = dedup["StockCode"].astype(str)
is_service = code.str.upper().isin(SERVICE_CODES) | code.str.lower().str.startswith("gift_")
products = dedup[~is_service]
clean = products[products["Price"] > 0].copy()
# The deck counts a product by its upper-cased StockCode (e.g. 85123a and 85123A are one SKU).
clean["StockCode"] = clean["StockCode"].astype(str).str.upper()

funnel = [
    {"step": "Data mentah", "rows": int(len(raw))},
    {"step": "Hapus duplikat persis", "rows": int(len(dedup))},
    {"step": "Pisahkan kode non-produk", "rows": int(len(products))},
    {"step": "Hapus Price ≤ 0", "rows": int(len(clean))},
]
check("Baris mentah", "1.067.371", len(raw))
check("Setelah hapus duplikat", "1.033.036", len(dedup))
check("Setelah pisahkan kode non-produk", "1.027.216", len(products), note="selisih 2 baris")
check("Baris bersih (Price > 0)", "1.021.254", len(clean))

clean["Revenue"] = clean["Quantity"] * clean["Price"]
clean["IsCancel"] = clean["Invoice"].astype(str).str.startswith("C")
clean["Month"] = clean["InvoiceDate"].dt.to_period("M")
cust = clean["Customer ID"]

Y1 = (clean["InvoiceDate"] >= "2009-12-01") & (clean["InvoiceDate"] < "2010-12-01")
Y2 = (clean["InvoiceDate"] >= "2010-12-01") & (clean["InvoiceDate"] < "2011-12-01")

# ---- KPI per period (slide 02) ----
kpi = {}
for name, m in (("Tahun-1", Y1), ("Tahun-2", Y2)):
    d = clean[m]
    sales = d[~d["IsCancel"]]
    gross = sales["Revenue"].sum()
    net = d["Revenue"].sum()
    orders = sales["Invoice"].nunique()
    kpi[name] = {
        "net": net, "gross": gross, "orders": orders,
        "customers": sales["Customer ID"].nunique(),
        "aov_gross": gross / orders, "aov_net": net / orders,
        "units_per_order": sales["Quantity"].sum() / orders,
        "products": sales["StockCode"].nunique(),
        "cancel_rate": -d.loc[d["IsCancel"], "Revenue"].sum() / gross,
    }
for name, deck_vals in (("Tahun-1", ("£9,16 jt", "19.743", "4.239", "£476", "285", "4.072", "2,6%")),
                        ("Tahun-2", ("£9,33 jt", "18.957", "4.293", "£508", "277", "3.796", "3,1%"))):
    k = kpi[name]
    check(f"{name} net revenue", deck_vals[0], k["net"] / 1e6, "£{:.2f} jt")
    check(f"{name} order", deck_vals[1], k["orders"])
    check(f"{name} pelanggan aktif", deck_vals[2], k["customers"])
    check(f"{name} nilai per order", deck_vals[3], k["aov_gross"], "£{:.0f}", note=f"net/order £{k['aov_net']:.0f}")
    check(f"{name} unit per order", deck_vals[4], k["units_per_order"], "{:.0f}")
    check(f"{name} produk terjual", deck_vals[5], k["products"])
    check(f"{name} cancellation", deck_vals[6], k["cancel_rate"] * 100, "{:.1f}%")

# ---- Monthly net revenue, Tahun-1 vs Tahun-2 (slide 02 line chart) ----
monthly = clean.groupby("Month")["Revenue"].sum()
labels = ["Des", "Jan", "Feb", "Mar", "Apr", "Mei", "Jun", "Jul", "Agu", "Sep", "Okt", "Nov"]
y1_months = pd.period_range("2009-12", "2010-11", freq="M")
y2_months = pd.period_range("2010-12", "2011-11", freq="M")
monthly_out = {
    "labels": labels,
    "tahun1": [round(float(monthly[p]), 2) for p in y1_months],
    "tahun2": [round(float(monthly[p]), 2) for p in y2_months],
}
check("Revenue Nov 2011", "£1,43 jt", monthly[pd.Period("2011-11")] / 1e6, "£{:.2f} jt")

# ---- Seasonal index (slide 06), Des 2009 - Nov 2011 ----
in24 = monthly[(monthly.index >= pd.Period("2009-12")) & (monthly.index <= pd.Period("2011-11"))]
by_cal = in24.groupby(in24.index.month).mean()
season_idx = (by_cal / in24.mean()).round(2)
check("Indeks musiman November", "1,83", float(season_idx[11]), "{:.2f}")
check("Indeks musiman Februari", "0,67", float(season_idx[2]), "{:.2f}")

# ---- Orders per hour and per weekday (slide 06) ----
# An order is timed by its last line (matches the deck's 6.369 orders at 12.00).
inv = clean[~clean["IsCancel"]].groupby("Invoice").agg(
    date=("InvoiceDate", "max"), value=("Revenue", "sum"), units=("Quantity", "sum"))
hour_counts = inv["date"].dt.hour.value_counts().sort_index()
check("Order pukul 12.00", "6.369", int(hour_counts.get(12, 0)))
check("Order pukul 07.00", "76", int(hour_counts.get(7, 0)))
wd_names = ["Sen", "Sel", "Rab", "Kam", "Jum", "Sab", "Min"]
wd_counts = inv["date"].dt.day_of_week.value_counts().reindex(range(7), fill_value=0)
check("Order hari Sabtu (seluruh periode)", "30", int(wd_counts[5]))
weekday_out = {"labels": wd_names, "orders": [int(v) for v in wd_counts]}
hour_out = {"labels": [f"{h:02d}.00" for h in hour_counts.index], "orders": [int(v) for v in hour_counts]}

check("Median nilai order", "£301", float(inv["value"].median()), "£{:.0f}")
check("Median unit per order", "148", float(inv["units"].median()), "{:.0f}")
big = inv["value"] >= 250
check("Porsi revenue dari order ≥ £250", "89%", inv.loc[big, "value"].sum() / inv["value"].sum() * 100, "{:.0f}%")
check("Porsi order ≥ £250", "57%", big.mean() * 100, "{:.0f}%")
sun = inv["date"].dt.day_of_week == 6
check("Nilai order rata-rata Minggu", "£370", float(inv.loc[sun, "value"].mean()), "£{:.0f}")
check("Nilai order rata-rata hari kerja", "£515", float(inv.loc[inv["date"].dt.day_of_week < 5, "value"].mean()), "£{:.0f}")

# ---- Top 10 + ABC (slides 03/05) ----
desc = clean.groupby("StockCode")["Description"].agg(lambda s: s.dropna().mode().iat[0] if s.notna().any() else "")
prod = clean.groupby("StockCode").agg(revenue=("Revenue", "sum"), qty=("Quantity", "sum"))
prod["name"] = desc
top_rev = prod.sort_values("revenue", ascending=False).head(10)
check("Top-1 revenue (REGENCY CAKESTAND 3 TIER)", "£314 rb", float(top_rev["revenue"].iat[0]) / 1e3, "£{:.0f} rb",
      note=str(top_rev["name"].iat[0]))
top_qty = prod.sort_values("qty", ascending=False).head(10)
check("Top-1 kuantitas (WORLD WAR 2 GLIDERS)", "104,4 rb", float(top_qty["qty"].iat[0]) / 1e3, "{:.1f} rb",
      note=str(top_qty["name"].iat[0]))
pos = prod[prod["revenue"] > 0].sort_values("revenue", ascending=False)
cum = pos["revenue"].cumsum() / pos["revenue"].sum()
n_a = int((cum < 0.80).sum() + 1)
check("Produk kelas A (80% revenue)", "21,9% · 1.037 SKU", f"{n_a / len(pos) * 100:.1f}% · {n_a:,} SKU")
n_c = int((cum > 0.95).sum())
check("Produk kelas C (5% revenue)", "51,6%", n_c / len(pos) * 100, "{:.1f}%")

# ---- Customer concentration: Lorenz + Gini (slide 08) ----
lorenz = {}
for label, m in (("all", slice(None)), ):
    rev = clean.dropna(subset=["Customer ID"]).groupby("Customer ID")["Revenue"].sum()
    rev = rev[rev > 0].sort_values()
    share = rev.cumsum() / rev.sum()
    n = len(rev)
    xs = np.arange(1, n + 1) / n
    gini = 1 - 2 * np.trapezoid(np.r_[0, share.values], np.r_[0, xs])
    top1 = 1 - share.iloc[int(np.floor(n * 0.99)) - 1]
    top10 = 1 - share.iloc[int(np.floor(n * 0.90)) - 1]
    pts = [0.0] + [round(float(share.iloc[max(int(np.ceil(n * p / 100)) - 1, 0)]), 4) for p in range(1, 101)]
    lorenz = {"x": list(range(0, 101)), "y": pts, "customers": n}
    check("Revenue dipegang 1% pelanggan teratas", "31%", top1 * 100, "{:.0f}%", note=f"n={n:,}")
    check("Revenue dipegang 10% pelanggan teratas", "63%", top10 * 100, "{:.0f}%")
    check("Koefisien Gini", "0,74", gini, "{:.2f}")

# ---- Cohort retention (slide 08) ----
buy = clean[(~clean["IsCancel"]) & clean["Customer ID"].notna()][["Customer ID", "Month"]].drop_duplicates()
first = buy.groupby("Customer ID")["Month"].min().rename("Cohort")
buy = buy.join(first, on="Customer ID")
buy["N"] = (buy["Month"] - buy["Cohort"]).apply(lambda x: x.n)
size = first.value_counts()
active = buy.groupby(["Cohort", "N"])["Customer ID"].nunique()
last_full = pd.Period("2011-11")


def retention(cohorts):
    out = []
    for n in range(1, 13):
        num = den = 0
        for c in cohorts:
            if c + n > last_full:
                continue
            num += active.get((c, n), 0)
            den += size[c]
        out.append(round(num / den * 100, 1) if den else None)
    return out


dec09 = retention([pd.Period("2009-12")])
new = retention(list(pd.period_range("2010-01", "2011-11", freq="M")))
cohort_out = {"labels": [f"B{n}" for n in range(1, 13)], "kohort_des_2009": dec09, "pelanggan_baru": new}
check("Retensi kohort Des 2009 bulan ke-12", "34%", dec09[-1], "{:.0f}%")
check("Retensi pelanggan baru bulan ke-12", "18%", new[-1], "{:.0f}%")

# ---- Customer flow Tahun-1 -> Tahun-2 (slide 07) ----
idrev = clean[clean["Customer ID"].notna()]
r1 = idrev[Y1.loc[idrev.index]].groupby("Customer ID")["Revenue"].sum()
r2 = idrev[Y2.loc[idrev.index]].groupby("Customer ID")["Revenue"].sum()
b1 = set(clean[Y1 & ~clean["IsCancel"]]["Customer ID"].dropna())
b2 = set(clean[Y2 & ~clean["IsCancel"]]["Customer ID"].dropna())
lost, kept, newc = b1 - b2, b1 & b2, b2 - b1
check("Pelanggan hilang", "1.531 · −£1,02 jt", f"{len(lost):,} · −£{r1.reindex(list(lost)).sum() / 1e6:.2f} jt")
check("Pelanggan bertahan", "2.708 · −£548 rb",
      f"{len(kept):,} · " + signed(r2.reindex(list(kept)).sum() - r1.reindex(list(kept)).sum(), "rb", 1e3))
check("Pelanggan baru", "1.585 · +£1,40 jt", f"{len(newc):,} · +£{r2.reindex(list(newc)).sum() / 1e6:.2f} jt")
check("Perubahan net revenue Tahun-1 → Tahun-2", "+£174,8 rb", signed(kpi["Tahun-2"]["net"] - kpi["Tahun-1"]["net"], "rb", 1e3, 1))

# ---- Weekly revenue, Sep-Nov 2011 backtest window (slide 10) ----
wk = clean.set_index("InvoiceDate")["Revenue"].resample("W-SUN").sum()  # Monday-Sunday weeks
wk.index = wk.index - pd.Timedelta(days=6)  # label each week by its Monday
window = wk[(wk.index >= "2011-09-05") & (wk.index <= "2011-11-28")]
weekly_out = {"labels": [d.strftime("%Y-%m-%d") for d in window.index], "revenue": [round(float(v), 2) for v in window]}
check("Puncak revenue mingguan aktual Sep–Nov 2011", "£369 rb", float(window.max()) / 1e3, "£{:.0f} rb",
      note=f"minggu {window.idxmax():%d %b}")

payload = {
    "source": "UCI Online Retail II (dataset 502), online_retail_II.xlsx, dihitung ulang dengan pandas",
    "funnel": funnel,
    "kpi": {k: {kk: float(vv) for kk, vv in v.items()} for k, v in kpi.items()},
    "monthly": monthly_out,
    "season_index": {int(k): float(v) for k, v in season_idx.items()},
    "orders_by_hour": hour_out,
    "orders_by_weekday": weekday_out,
    "lorenz": lorenz,
    "cohort": cohort_out,
    "weekly_sep_nov_2011": weekly_out,
    "top_revenue": [{"code": c, "name": r["name"], "revenue": round(float(r["revenue"]), 2)} for c, r in top_rev.iterrows()],
    "top_qty": [{"code": c, "name": r["name"], "qty": int(r["qty"])} for c, r in top_qty.iterrows()],
    "checks": checks,
}
OUT.parent.mkdir(parents=True, exist_ok=True)
OUT.write_text("window.RECOMPUTED = " + json.dumps(payload, ensure_ascii=False, indent=1) + ";\n", encoding="utf-8")
print("wrote", OUT)

# ---- Filter data for the Streamlit dashboard: every Periode × Negara combination ----
# Distinct customers and products are not additive across filters, so each combination is
# counted from the rows directly. Output: dashboard/explore.json (the HTML site does not use it).
EXPLORE = ROOT / "dashboard" / "explore.json"
PERIODS = {"Tahun-1": Y1, "Tahun-2": Y2, "Keduanya": Y1 | Y2}
MONTHS = {"Tahun-1": pd.period_range("2009-12", "2010-11", freq="M"), "Tahun-2": pd.period_range("2010-12", "2011-11", freq="M"),
          "Keduanya": pd.period_range("2009-12", "2011-11", freq="M")}
in_scope = clean[Y1 | Y2]
by_country = in_scope.groupby("Country")["Revenue"].sum().sort_values(ascending=False)
TOP_COUNTRIES = [c for c in by_country.index if c != "United Kingdom"][:10]
GROUPS = {"Semua negara": None, "Inggris": "uk", "Luar Inggris": "non-uk", **{c: c for c in TOP_COUNTRIES}}


def in_group(df, group):
    if group is None:
        return pd.Series(True, index=df.index)
    if group == "uk":
        return df["Country"] == "United Kingdom"
    if group == "non-uk":
        return df["Country"] != "United Kingdom"
    return df["Country"] == group


def kpi_of(d):
    sales = d[~d["IsCancel"]]
    gross, orders = float(sales["Revenue"].sum()), int(sales["Invoice"].nunique())
    return {"net": round(float(d["Revenue"].sum()), 2), "gross": round(gross, 2), "orders": orders,
            "customers": int(sales["Customer ID"].nunique()), "products": int(sales["StockCode"].nunique()),
            "aov": round(gross / orders, 2) if orders else None,
            "units_per_order": round(float(sales["Quantity"].sum()) / orders, 1) if orders else None,
            "cancel_rate": round(-float(d.loc[d["IsCancel"], "Revenue"].sum()) / gross, 4) if gross else None}


def top10(d, col):
    p = d.groupby("StockCode").agg(revenue=("Revenue", "sum"), qty=("Quantity", "sum")).sort_values(col, ascending=False).head(10)
    return [{"code": c, "name": str(desc.get(c, "")), "revenue": round(float(r["revenue"]), 2), "qty": int(r["qty"])} for c, r in p.iterrows()]


explore = {"periods": list(PERIODS), "groups": list(GROUPS), "cells": {}, "countries": {}}
for pname, pmask in PERIODS.items():
    explore["cells"][pname] = {}
    for gname, group in GROUPS.items():
        d = clean[pmask & in_group(clean, group)]
        inv_t = d[~d["IsCancel"]].groupby("Invoice")["InvoiceDate"].max()  # an order is timed by its last line
        sales = d[~d["IsCancel"]]
        per_month = pd.DataFrame({
            "net": d.groupby("Month")["Revenue"].sum(), "gross": sales.groupby("Month")["Revenue"].sum(),
            "orders": sales.groupby("Month")["Invoice"].nunique(), "customers": sales.groupby("Month")["Customer ID"].nunique(),
            "products": sales.groupby("Month")["StockCode"].nunique(), "units": sales.groupby("Month")["Quantity"].sum(),
            "cancelled": -d[d["IsCancel"]].groupby("Month")["Revenue"].sum(),
        }).reindex(MONTHS[pname]).fillna(0.0)
        explore["cells"][pname][gname] = {
            "kpi": kpi_of(d),
            "monthly": {
                "labels": [str(m) for m in MONTHS[pname]],
                "net": [round(float(v), 2) for v in per_month["net"]],
                "orders": [int(v) for v in per_month["orders"]],
                "customers": [int(v) for v in per_month["customers"]],
                "products": [int(v) for v in per_month["products"]],
                "units_per_order": [round(float(u / o), 1) if o else None for u, o in zip(per_month["units"], per_month["orders"])],
                "aov": [round(float(g / o), 2) if o else None for g, o in zip(per_month["gross"], per_month["orders"])],
                "cancel_rate": [round(float(c / g), 4) if g else None for c, g in zip(per_month["cancelled"], per_month["gross"])],
            },
            "orders_by_hour": [int(v) for v in inv_t.dt.hour.value_counts().reindex(range(24), fill_value=0)],
            "orders_by_weekday": [int(v) for v in inv_t.dt.day_of_week.value_counts().reindex(range(7), fill_value=0)],
            "top_revenue": top10(d, "revenue"), "top_qty": top10(d, "qty"),
        }
    d = clean[pmask]
    sales = d[~d["IsCancel"]]
    tbl = pd.DataFrame({"net": d.groupby("Country")["Revenue"].sum(), "orders": sales.groupby("Country")["Invoice"].nunique(),
                        "customers": sales.groupby("Country")["Customer ID"].nunique()}).fillna(0).sort_values("net", ascending=False)
    explore["countries"][pname] = [{"country": c, "net": round(float(r["net"]), 2), "orders": int(r["orders"]), "customers": int(r["customers"])}
                                   for c, r in tbl.iterrows()]

EXPLORE.write_text(json.dumps(explore, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")
t2 = explore["cells"]["Tahun-2"]["Semua negara"]["kpi"]
print(f"wrote {EXPLORE} ({EXPLORE.stat().st_size // 1024} KB): Tahun-2 net £{t2['net'] / 1e6:.2f} jt, {t2['orders']} order, {t2['customers']} pelanggan")
