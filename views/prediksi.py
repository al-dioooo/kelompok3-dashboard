"""Prediksi & Rekomendasi: model results from the deck (not affected by filters) and the decisions they support."""
from datetime import date

import pandas as pd
import streamlit as st

from dashboard import charts, ui
from dashboard.context import selection
from dashboard.data import load_deck, load_recomputed
from dashboard.fmt import MONTHS_ID, gbp, gbp_short, nf, parse_gbp, parse_pct, pct_signed

s = selection()
D, R = load_deck(), load_recomputed()
ui.page_header("Prediksi & Rekomendasi", "Model dari pitch deck Kelompok 3 · semua negara · forecast dilatih s.d. 29 Agu 2011")
ui.model_note()

cols = st.columns(5, gap="small")
ui.kpi(cols[0], "wape", "WAPE revenue", "12,1%", None, help="WAPE seasonal ratio, backtest 13 minggu Sep–Nov 2011 (deck slide 10).")
ui.kpi(cols[1], "sku", "WAPE per SKU", "47,5%", None, help="WAPE Spark GBTRegressor, 696 SKU kelas A; seasonal naive 59,2% (deck slide 10).")
ui.kpi(cols[2], "auc", "AUC churn", "0,797", None, help="Random Forest: akan belanja lagi dalam 90 hari? (deck slide 11).")
ui.kpi(cols[3], "clv", "CLV 52 minggu", D["clvTotal"], None, help="BG/NBD + Gamma-Gamma, 5.814 pelanggan ber-ID (deck slide 11).")
ui.kpi(cols[4], "roi", "ROI kampanye", D["campaign"]["roi"], None, help="£78,7 rb ekspektasi profit dari budget £15 rb (deck slide 13).")

left, right = st.columns([3, 2], gap="medium")
with left, ui.panel("weekly", "Revenue mingguan Sep–Nov 2011 (backtest)", "Data UCI", False,
                    "Aktual dari data. Deck tidak mencetak angka garis prediksinya, jadi hanya akurasinya yang ditampilkan di tabel."):
    w = R["weekly_sep_nov_2011"]
    labels = [f"{date.fromisoformat(d).day} {MONTHS_ID[date.fromisoformat(d).month - 1]}" for d in w["labels"]]
    fig = charts.line_ghost(labels, w["revenue"], [gbp(v) for v in w["revenue"]], "Aktual", height=250,
                            ticks=([100_000, 200_000, 300_000, 400_000], ["£100 rb", "£200 rb", "£300 rb", "£400 rb"]))
    fig.update_yaxes(range=[100_000, 420_000])
    fig.update_xaxes(tickangle=0, tickmode="array", tickvals=labels[::2])
    ui.chart(fig, "weekly")
    ui.table(pd.DataFrame({"Model": [x["model"] for x in D["backtestModels"]],
                           "WAPE": [parse_pct(x["wape"]) for x in D["backtestModels"]],
                           "Bias total": pd.array([parse_pct(x["bias"]) for x in D["backtestModels"]], dtype="Float64"), "Catatan": [x["note"] for x in D["backtestModels"]]}),
             {"WAPE": lambda v: f"{nf(v * 100, 1)}%", "Bias total": pct_signed})
with right, ui.panel("forecast", "Ramalan 13 minggu (Des 2011 – Feb 2012)", "Deck slide 10", False,
                     "Total £1,77 jt. Dua minggu pucat = toko tutup Natal."):
    f = D["forecast13"]
    fig = charts.bar_ghost(f["labels"], f["values"], [f"£{v} rb" for v in f["values"]], "Ramalan", height=250)
    fig.update_traces(marker_color=[ui.C["blue_soft"] if i in (2, 3) else ui.C["blue"] for i in range(13)])
    fig.update_xaxes(tickangle=0, tickmode="array", tickvals=f["labels"][::2])
    fig.update_yaxes(tickprefix="£", ticksuffix=" rb")
    ui.chart(fig, "forecast")
    with st.expander("Lihat data"):
        ui.table(pd.DataFrame({"Minggu mulai": f["labels"], "Ramalan (£ rb)": f["values"]}))

a, b = st.columns(2, gap="medium")
with a, ui.panel("auc", "Prediksi pelanggan kembali (AUC ROC)", "Deck slide 11", False,
                 "Semua model hampir setara; risiko churn memakai Random Forest."):
    au = D["auc"]
    ui.chart(charts.hbar([x["model"] for x in au], [x["value"] for x in au], [nf(x["value"], 3) for x in au],
                         [ui.C["blue"]] + [ui.C["blue_soft"]] * (len(au) - 1), xrange=[0, 1.15]), "auc")
with b, ui.panel("lift", "Lift per desil skor churn", "Deck slide 11", False, "D1 = paling yakin kembali; garis = acak (1,0×)."):
    lf = D["lift"]
    fig = charts.bar_ghost(lf["labels"], lf["values"], [f"{nf(v, 1)}×" for v in lf["values"]], "Lift", height=230, ref=(1, "acak"))
    fig.update_traces(marker_color=[ui.C["blue"] if v > 1 else ui.C["blue_soft"] for v in lf["values"]])
    fig.update_yaxes(ticksuffix="×")
    ui.chart(fig, "lift")


def _reset_newsvendor(cu: float, co: float) -> None:
    st.session_state["cu"], st.session_state["co"] = cu, co


nv = D["newsvendor"]
left, right = st.columns([1, 2], gap="medium")
with left, ui.panel("newsvendor", "Simulator service level (newsvendor)", "Rumus deck slide 12", False):
    st.session_state.setdefault("cu", nv["cu"])
    st.session_state.setdefault("co", nv["co"])
    cu = st.slider("Cu · margin hilang per £ saat stok habis", 0.05, 1.0, step=0.005, key="cu", format="%.3f")
    co = st.slider("Co · biaya kelebihan stok per £", 0.05, 1.0, step=0.005, key="co", format="%.3f")
    s_star = cu / (cu + co)
    st.metric("Service level optimal s*", f"{nf(s_star * 100)}%", help="s* = Cu / (Cu + Co)")
    st.caption(f"Kehabisan stok {nf(cu / co, 1)}× lebih mahal dari kelebihan stok. Nilai deck: Cu 0,45 dan Co 0,165 → 73%.")
    st.button("Kembalikan ke nilai deck", on_click=_reset_newsvendor, args=(nv["cu"], nv["co"]), icon=":material/restart_alt:")
with right, ui.panel("policies", "Kebijakan stok: backtest peak Sep–Nov 2011, 696 SKU", "Deck slide 12", False,
                     "Ensemble GBT + naif terpilih: biaya −£7,3 rb dan modal stok −£415 rb dibanding naif polos; fill rate 82,9% vs 87,7%."):
    pol = D["policies"]

    ui.table(pd.DataFrame({"Kebijakan": [f'{p["policy"]} · {p["status"]}' for p in pol], "Biaya validasi": [parse_gbp(p["costVal"]) for p in pol],
                           "Biaya test": [parse_gbp(p["costTest"]) for p in pol], "Fill rate": [parse_pct(p["fill"]) for p in pol],
                           "SKU habis": [parse_pct(p["stockout"]) for p in pol], "Nilai stok": [parse_gbp(p["stock"]) for p in pol]}),
             {"Biaya validasi": gbp_short, "Biaya test": gbp_short, "Nilai stok": gbp_short, "Fill rate": lambda v: f"{nf(v * 100, 1)}%",
              "SKU habis": lambda v: f"{nf(v * 100, 1)}%"})
    sp = D["stockPlan"]
    st.caption(f"Rencana 13 minggu: total nilai stok {sp['total']} untuk 696 SKU; reorder point = demand × L + z·σ·√L. "
               + " · ".join(f"{x['name']}: {x['units']} ({x['value']})" for x in sp["items"]))

cp = D["campaign"]
a, b = st.columns([3, 2], gap="medium")
with a, ui.panel("campaign", "Kampanye retensi (knapsack)", "Deck slide 13", False, "Budget £15 rb, 5.800 pelanggan, maksimal satu aksi per pelanggan."):
    ui.table(pd.DataFrame({"Aksi": [x["name"] for x in cp["actions"]], "Pelanggan": [int(x["count"].replace(".", "")) for x in cp["actions"]],
                           "Biaya": [parse_gbp(x["spend"]) for x in cp["actions"]], "Ekspektasi profit": [parse_gbp(x["gain"]) for x in cp["actions"]],
                           "Porsi budget": [x["share"] / 100 for x in cp["actions"]]}),
             {"Pelanggan": nf, "Biaya": lambda v: f"£{nf(v)}", "Ekspektasi profit": lambda v: gbp_short(v, signed_=True),
              "Porsi budget": lambda v: f"{nf(v * 100)}%"})
    st.caption(cp["lessons"][0]["text"])
with b, ui.panel("markets", "Pasar di bawah potensi", "Deck slide 14", False, "Potensi revenue per tahun. Biru tua = pasar dekat yang direkomendasikan."):
    mk = D["markets"]
    ui.chart(charts.hbar([x["name"] for x in mk], [x["value"] for x in mk], [x["label"] for x in mk],
                         [ui.C["blue"] if x["name"] in ("Netherlands", "Ireland", "Belgium") else ui.C["blue_soft"] for x in mk], xrange=[0, 44]), "markets")
a, b = st.columns(2, gap="medium")
with a, ui.panel("bundles", "Bundle sering dibeli bersama (FP-Growth)", "Deck slide 14", False, D["bundleNote"]):
    ui.table(pd.DataFrame({"Aturan": [x["rule"] for x in D["bundles"]],
                           "Confidence": [int(x["conf"].rstrip("%")) / 100 for x in D["bundles"]],
                           "Lift": [float(x["lift"].rstrip("×").replace(",", ".")) for x in D["bundles"]],
                           "Nilai/tahun": [parse_gbp(x["value"]) for x in D["bundles"]]}),
             {"Confidence": lambda v: f"{nf(v * 100)}%", "Lift": lambda v: f"{nf(v, 1)}×", "Nilai/tahun": gbp_short})

with b, ui.panel("decisions", "Rekomendasi", "Deck slide 14 & 16", False):
    st.markdown("\n".join(f"{i}. **{d['title']}**: {d['text']}" for i, d in enumerate(D["decisions"], 1)))
    st.markdown("**Kalender promosi**\n\n" + "\n".join(f"- **{x['when']}**: {x['what']}" for x in D["calendarActions"]))
