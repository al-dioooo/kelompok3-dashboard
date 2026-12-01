"""One function per dashboard tab. Headlines and takeaways are the deck's own text."""
from datetime import date

import pandas as pd
import streamlit as st

from . import charts
from .fmt import gbp, nf, signed
from .ui import C, block_head, card, chart, data_uri, esc, phead, source, table, takeaway, tiles

MONTHS = ["Jan", "Feb", "Mar", "Apr", "Mei", "Jun", "Jul", "Agu", "Sep", "Okt", "Nov", "Des"]
IN_BOTH = {"WHITE HANGING HEART T-LIGHT HOLDER", "JUMBO BAG RED RETROSPOT", "SMALL POPCORN HOLDER", "ASSORTED COLOUR BIRD ORNAMENT"}


def hero(D: dict) -> None:
    team = " · ".join(D["team"][:2]) + "<br>" + " · ".join(D["team"][2:])
    ladder = "".join(f'<div class="step"><div class="lv">{l["level"]}</div><div class="q">{l["q"]}</div>'
                     f'<div class="v">{l["value"]}</div><div class="vt">{l["valueText"]}</div></div>' for l in D["ladder"])
    st.html(f'''<header class="hero"><div class="wrap"><div>
      <div class="logo"><span class="mark"><img src="{data_uri("icons/ikon-chart.svg")}" alt=""></span>csv.analytics</div>
      <p class="eyebrow">Teknologi Big Data · Pertemuan 3 · Kelompok 3 · Dashboard (Streamlit)</p>
      <h1>Sejuta transaksi, empat pertanyaan, satu keputusan.</h1>
      <p class="lead">Analitik 1.067.371 baris transaksi Online Retail II (Des 2009 – Des 2011) dari descriptive sampai prescriptive, diproses dengan PySpark.</p>
      <span class="pill"><span class="num">4</span>4 level analitik Gartner · PySpark 4.3 + Spark MLlib</span>
      <div class="team"><div><div class="k">KELOMPOK 3 · CSV</div>{team}</div><div><div class="k">TRPL · SEKOLAH VOKASI IPB</div>Teknologi Big Data 2026</div></div>
    </div><div class="ladder-mini">{ladder}</div></div></header>''')


# ---------------------------------------------------------------- Masalah (slide 02)
def masalah(D: dict, R: dict) -> None:
    block_head("Masalah · Gambaran dalam Angka", "Tahun-1 vs Tahun-2", "Sejuta transaksi, tapi <em>revenue Tahun-2 hanya naik 1,9%</em>.",
               "Toko giftware online asal Inggris dengan <b>pelanggan mayoritas grosir</b>. Tahun-1 = Des 2009–Nov 2010, Tahun-2 = Des 2010–Nov 2011 (masing-masing 12 bulan penuh).")
    m = R["monthly"]
    c1, c2, c3 = st.columns(3, gap="medium")
    with c1:
        phead(1, "Revenue bulanan: Tahun-2 menempel Tahun-1")
        fig = charts.lines(m["labels"], [("Tahun-1", m["tahun1"], C["grey"], [gbp(v) for v in m["tahun1"]]),
                                         ("Tahun-2", m["tahun2"], C["blue"], [gbp(v) for v in m["tahun2"]])],
                           height=420, annotate=(m["labels"][-1], m["tahun2"][-1], f"Nov 2011: {gbp(m['tahun2'][-1])}"))
        fig.update_yaxes(tickvals=[400000, 800000, 1200000], ticktext=["£400 rb", "£800 rb", "£1,2 jt"])
        chart("Net revenue per bulan", fig, pd.DataFrame({"Bulan": m["labels"], "Tahun-1": [gbp(v) for v in m["tahun1"]],
                                                          "Tahun-2": [gbp(v) for v in m["tahun2"]]}), src="data", key="monthly")
    with c2:
        phead(2, "KPI per periode")
        rows = [[f"<b>{k['metric']}</b>", k["y1"], f"<b>{k['y2']}</b>", f'<span class="chip {"pos" if k["good"] else "neg"}">{k["delta"]}</span>'] for k in D["kpi"]]
        card("Metrik per tahun", table(["Metrik", "Tahun-1", "Tahun-2", "Δ"], rows, right=(1, 2, 3)) +
             '<p class="note">Ketujuh metrik dihitung ulang dari data UCI: 13 dari 14 angka sama persis (lihat tab Cek data).</p>', slide="02")
        tiles([{"value": "31%", "text": "revenue dipegang 1% pelanggan teratas"}, {"value": "0,74", "text": "koefisien Gini: sangat terkonsentrasi"}], cls="c6")
    with c3:
        phead(3, "Yang ikut terlihat")
        st.html('<div class="list">' + "".join(
            f'<div class="tile finding"><img src="{data_uri("icons/" + f["icon"])}" alt=""><div><div class="v{" blue" if f.get("accent") else ""}">{f["value"]}</div>'
            f'<div class="tx">{f["text"]}</div></div></div>' for f in D["findings"]) + "</div>")
    takeaway("Order turun 4,0% walau nilai per order naik 6,8%: masalah utamanya ada di <em>frekuensi dan retensi pelanggan</em>, bukan di jumlah produk.")
    source("Sumber: UCI Online Retail II (1.067.371 baris) · diolah dengan PySpark · revenue net = penjualan − pembatalan, tanpa ongkir dan fee")


# ---------------------------------------------------------------- Data (slides 03, 04, 15)
def data(D: dict, R: dict) -> None:
    block_head("Data · Sumber &amp; Cleaning", "5 dataset · PySpark", "Lima sumber data, dan cleaning yang <em>mengoreksi Top 10 lama</em>.")
    c1, c2 = st.columns([5, 7], gap="medium")
    with c1:
        phead(1, "Lima sumber data")
        st.html('<div class="list">' + "".join(f'<div class="src-item"><span class="nm">{s["name"]}</span><span class="ds">{s["desc"]}</span>'
                                               f'<span class="us">{s["use"]}</span></div>' for s in D["sources"]) + "</div>")
    with c2:
        phead(2, "Funnel cleaning (PySpark)")
        f = D["funnel"]
        names = [s["step"] + (f"  (−{nf(f[i - 1]['rows'] - s['rows'])})" if i else "") for i, s in enumerate(f)]
        fig = charts.hbar(names, [s["rows"] for s in f], [C["blue"] if i == len(f) - 1 else C["grey"] for i in range(len(f))],
                          [nf(s["rows"]) for s in f], xrange=[0, 1.2e6])
        chart("Baris tersisa per langkah", fig, pd.DataFrame({"Langkah": [s["step"] for s in f], "Baris (deck)": [nf(s["rows"]) for s in f],
                                                              "Baris (dihitung ulang)": [nf(s["rows"]) for s in R["funnel"]]}),
              slide="03", sub="Dihitung ulang dari file UCI: 1.067.371 → 1.033.036 → 1.027.218 → 1.021.254. Hasil akhir sama persis; langkah ke-3 selisih 2 baris.", key="funnel")
    phead(3, "Koreksi Top 10 revenue (Pertemuan 3)")
    rows = [[f"{i + 1:02d}", f'<span style="color:{C["neg"]}">{r["before"]}</span>' if r.get("wrong") else r["before"], r["beforeVal"], r["after"], f"<b>{r['afterVal']}</b>"]
            for i, r in enumerate(D["top10Correction"])]
    card("Cara lama · per Description vs versi bersih · per StockCode",
         table(["#", "Cara lama · per Description", "Revenue", "Versi bersih · per StockCode", "Revenue net"], rows, right=(2, 4)), slide="03")
    takeaway("Tanpa cleaning, ongkos kirim (DOTCOM POSTAGE £322 rb, POSTAGE £112 rb) ikut jadi “produk terlaris”; revisi menghitung <em>per StockCode dengan revenue net</em>.")

    block_head("Metode · Tangga Analitik Gartner", "Hindsight → Optimization", "Empat pertanyaan, <em>satu jawaban per anak tangga</em>.")
    st.html('<div class="ladder">' + "".join(
        f'<div class="lvl"><div class="lname">{l["level"]}</div><div class="lq">{l["q"]}</div><ul>{"".join(f"<li>{m}</li>" for m in l["methods"])}</ul>'
        f'<div class="lv">{l["value"]}</div><div class="csub">{l["valueText"]}</div><div class="tools-row">{"".join(f"<span>{t}</span>" for t in l["tools"])}</div></div>'
        for l in D["ladder"]) + "</div>")
    takeaway("Level 1–3 menjelaskan dan meramal; baru level 4 yang mengubahnya menjadi <em>keputusan dengan dampak yang bisa dihitung</em> dalam £.")

    block_head("Teknologi · Pipeline Big Data", "PySpark 4.3 · Spark MLlib")
    card("Alur kerja", '<div class="pipeline">' + "".join(f"<div><b>{p[0]}</b><span>{p[1]}</span></div>" for p in D["pipeline"]) + "</div>"
         '<div class="stack">' + "".join(f"<span>{s}</span>" for s in D["stack"]) + "</div>"
         '<p class="note">Online Retail II (UCI · xlsx → CSV · 1.067.371 baris) → Spark DataFrame (dedup · filter · Window) → Parquet per tahun (1.021.254 baris bersih) → Spark MLlib (KMeans, GBTRegressor, RandomForest, FPGrowth) + statsmodels · scipy → optimasi (newsvendor · knapsack). Data tetap lokal.</p>', slide="15")


# ---------------------------------------------------------------- Descriptive (slides 05, 06)
def descriptive(D: dict, R: dict) -> None:
    block_head("Descriptive · Produk", "Level 1 · Hindsight", "Yang paling laku <em>belum tentu</em> yang paling menghasilkan.")
    c1, c2 = st.columns(2, gap="medium")
    for col, n, key, title, unit_title, sub, xmax, other in (
        (c1, 1, "topRevenue", "Top 10 revenue net", "Revenue net per produk (£ rb)", "REGENCY CAKESTAND juara revenue, tapi #51 menurut kuantitas: harga per unitnya tinggi.", 420, "Peringkat qty"),
        (c2, 2, "topQty", "Top 10 kuantitas net", "Unit terjual net (rb)", "WORLD WAR 2 GLIDERS paling banyak terjual, tapi hanya peringkat #152 menurut revenue.", 140, "Peringkat revenue")):
        t = D[key]
        with col:
            phead(n, title)
            fig = charts.hbar([x["name"] for x in t], [x["value"] for x in t], [C["blue"] if x["name"] in IN_BOTH else C["grey"] for x in t],
                              [f'{x["label"]}  ·  {x["rank"]}' for x in t], xrange=[0, xmax])
            chart(unit_title, fig, pd.DataFrame({"#": range(1, 11), "Produk": [x["name"] for x in t], "Nilai": [x["label"] for x in t], other: [x["rank"] for x in t]}),
                  slide="05", sub=sub, key=key)
    st.caption("Batang biru = 4 produk yang masuk Top 10 revenue dan Top 10 kuantitas sekaligus.")
    tiles(D["abc"])
    takeaway("Prioritas stok dan promosi jangan hanya mengikuti kuantitas: produk murah yang laku (Gliders, Cake Cases) <em>berbeda dengan produk penghasil uang</em> (Cakestand, Hanging Heart).")

    block_head("Descriptive · Musim &amp; Waktu", "Puncak Sep–Nov", "<em>November 1,83× rata-rata bulanan</em>, dan Sabtu praktis tutup.",
               "Pola tahunan berulang: datar Januari–Agustus, lalu <b>naik tajam sampai November</b>. Order masuk Selasa–Kamis siang, pola khas pembeli grosir.")
    c1, c2 = st.columns(2, gap="medium")
    s = D["seasonIndex"]
    with c1:
        phead(1, "Indeks musiman bulanan (1,0 = rata-rata)")
        colors = [C["blue"] if 8 <= i <= 10 else C["blue_soft"] if i == 7 else C["grey"] for i in range(12)]
        text = [nf(v, 2) if i in (1, 8, 9, 10) else "" for i, v in enumerate(s["values"])]
        fig = charts.vbar(s["labels"], s["values"], colors, text, height=300, yrange=[0, 2.05], ref=(1, "rata-rata"),
                          hover=[f"{nf(v, 2)}× rata-rata" for v in s["values"]])
        chart("Indeks revenue per bulan kalender", fig, pd.DataFrame({"Bulan": s["labels"], "Indeks (deck)": [nf(v, 2) for v in s["values"]],
                                                                       "Indeks (dihitung ulang)": [nf(R["season_index"][str(i + 1)], 2) for i in range(12)]}), slide="06", key="season")
        tiles(D["seasonTiles"], cls="c6")
    with c2:
        phead(2, "Order per jam (UTC)")
        h = D["ordersByHour"]
        peak = h["values"].index(max(h["values"]))
        colors = [C["blue"] if i == peak else C["blue_soft"] if 3 <= i <= 8 else C["grey"] for i in range(len(h["values"]))]
        fig = charts.hbar(h["labels"], h["values"], colors, [nf(v) for v in h["values"]], xrange=[0, 7600])
        chart("Jumlah order per jam", fig, pd.DataFrame({"Jam (UTC)": h["labels"], "Order": [nf(v) for v in h["values"]]}),
              slide="06", sub="Puncak 12.00 (6.369 order); nyaris nol di luar 08.00–18.00.", key="hour")
    c1, c2 = st.columns([4, 8], gap="medium")
    with c1:
        phead(3, "Order per hari")
        w = R["orders_by_weekday"]
        top = max(w["orders"])
        fig = charts.vbar(w["labels"], w["orders"], [C["blue"] if v == top else C["grey"] for v in w["orders"]],
                          [nf(v) if v == top or i == 5 else "" for i, v in enumerate(w["orders"])], height=200,
                          hover=[f"{nf(v)} order" for v in w["orders"]])
        chart("Jumlah order per hari", fig, pd.DataFrame({"Hari": w["labels"], "Order (Des 2009–Des 2011)": [nf(v) for v in w["orders"]]}),
              src="data", sub="Sabtu: 30 order selama dua tahun.", key="weekday")
    with c2:
        phead(4, "Nilai order")
        tiles(D["orderTiles"], blue=False)
    takeaway("<em>Agustus adalah bulan persiapan</em>: stok kategori musiman dan katalog grosir harus siap sebelum September; kirim email Selasa–Kamis pukul 12.00.")
    source("Indeks = rata-rata revenue bulan ÷ rata-rata semua bulan (Des 2009–Nov 2011) · jam dalam UTC · 46.921 invoice · Desember normal karena toko tutup ±10 hari")


# ---------------------------------------------------------------- Diagnostic (slides 07, 08, 09)
def diagnostic(D: dict, R: dict) -> None:
    block_head("Diagnostic · Revenue Bridge", "Level 2 · Insight", "Revenue tertahan karena <em>pelanggan makin jarang order</em>.",
               "Dekomposisi LMDI memecah perubahan revenue pelanggan ber-ID menjadi efek <b>jumlah pelanggan × frekuensi order × nilai per order</b>; rekonsiliasi tepat ke £1.")
    st.html('<div class="kpis">' + "".join(f'<div class="kpi{" focus" if k.get("focus") else ""}"><div class="lb">{k["label"]}</div><div class="v">{k["value"]}</div>'
                                         f'<div class="sb">{k["sub"]}</div></div>' for k in D["bridgeKpi"]) + "</div>")
    c1, c2 = st.columns(2, gap="medium")
    with c1:
        b = D["bridge"]
        fig = charts.hbar([x["factor"] for x in b], [x["value"] for x in b], [C["neg"] if x["value"] < 0 else C["blue"] for x in b],
                          [x["label"] + (" · " + x["note"] if x.get("note") else "") for x in b], xrange=[-480, 480])
        chart("Revenue bridge · dekomposisi LMDI", fig, pd.DataFrame({"Faktor": [x["factor"] for x in b] + ["Total"], "Kontribusi": [x["label"] for x in b] + ["+£174,8 rb"]}),
              slide="07", sub="Kontribusi tiap faktor terhadap perubahan net revenue Tahun-1 → Tahun-2. Total: £9,16 jt → £9,33 jt (+£174,8 rb).", key="bridge")
    with c2:
        f = D["flow"]
        fig = charts.hbar([f'{x["group"]} ({x["customers"]})' for x in f], [x["value"] for x in f], [C["neg"] if x["value"] < 0 else C["blue"] for x in f],
                          [x["label"] for x in f], xrange=[-1900, 1900])
        chart("Customer flow · pelanggan ber-ID", fig, pd.DataFrame({"Kelompok": [x["group"] for x in f], "Pelanggan": [x["customers"] for x in f], "Perubahan revenue": [x["label"] for x in f]}),
              slide="07", sub="Dari 2.708 pelanggan yang bertahan, hanya 1.116 yang belanja lebih banyak.", key="flow")
        comp = D["composition"]
        st.html('<div class="ctitle">Komposisi pelanggan Tahun-2 (4.293)</div><div class="seg-bar">' + "".join(
            f'<div class="{"b2" if i else ""}" style="flex:{c["count"]};{"" if i else "background:" + C["blue"]}">{nf(c["count"])} {c["label"]} ({c["pct"]}%)</div>'
            for i, c in enumerate(comp)) + '</div><p class="note">Pelanggan baru hanya menutup kehilangan; basis lama terus menyusut. Ketiga kelompok dihitung ulang dari data: angkanya sama persis.</p>')
    takeaway("Pertumbuhan Tahun-2 sepenuhnya datang dari pelanggan baru dan guest; pelanggan lama makin jarang order, jadi <em>prioritas pertama adalah retensi</em>.")
    source("Pelanggan ber-ID = baris dengan Customer ID (77,2% baris) · guest tidak bisa dilacak antar periode · retensi = pelanggan Tahun-1 yang kembali di Tahun-2")

    block_head("Diagnostic · Segmentasi &amp; Retensi", "K-Means · Spark MLlib · k=4", "Champions = 20% pelanggan, tapi <em>74% revenue</em>.",
               "K-Means (Spark MLlib) atas log recency, frequency, monetary membentuk <b>4 segmen</b>; konsentrasi dan retensi kohort menjelaskan kenapa kehilangan pelanggan langsung terasa.")
    seg = D["segments"]
    c1, c2 = st.columns(2, gap="medium")
    with c1:
        phead(1, "Porsi pelanggan vs porsi revenue per segmen")
        names = [x["name"] for x in seg]
        fig = charts.grouped(names, [("% pelanggan", [x["pctCust"] for x in seg], C["grey"], [f'{x["pctCust"]}%' for x in seg]),
                                     ("% revenue", [x["pctRev"] for x in seg], C["blue"], [f'{x["pctRev"]}%' for x in seg])], height=300)
        chart("% pelanggan dan % revenue", fig, pd.DataFrame({"Segmen": names, "% pelanggan": [f'{x["pctCust"]}%' for x in seg], "% revenue": [f'{x["pctRev"]}%' for x in seg]}),
              slide="08", key="segments")
        co = R["cohort"]
        fig = charts.lines(co["labels"], [("kohort Des 2009", co["kohort_des_2009"], C["grey"], [f"{nf(v, 1)}%" for v in co["kohort_des_2009"]]),
                                          ("pelanggan baru", co["pelanggan_baru"], C["blue"], [f"{nf(v, 1)}%" for v in co["pelanggan_baru"]])],
                           height=240, yrange=[0, 60], end_labels=True)
        fig.update_yaxes(ticksuffix="%", dtick=25)
        chart("Retensi kohort · % kembali di bulan ke-N", fig, pd.DataFrame({"Bulan ke-N": co["labels"], "Kohort Des 2009": [f"{nf(v, 1)}%" for v in co["kohort_des_2009"]],
                                                                             "Pelanggan baru": [f"{nf(v, 1)}%" for v in co["pelanggan_baru"]]}), src="data",
              sub="Deck mencetak 34% (kohort Des 2009) dan 18% (pelanggan baru) di B12; data UCI memberi 38% dan 18%.", key="cohort")
    with c2:
        phead(2, "Profil segmen & aksi utama")
        rows = [[x["name"], x["customers"], x["recency"], x["freq"], x["median"], f"<b>{x['p90']}</b>", x["action"]] for x in seg]
        card("Profil segmen", table(["Segmen", "Pelanggan", "Recency", "Frek.", "Nilai median", "P(beli 90 hr)", "Aksi utama"], rows, right=(1, 2, 3, 4, 5), hl=(2,)), slide="08")
        c21, c22 = st.columns([7, 5], gap="small")
        with c21:
            L = R["lorenz"]
            chart("Kurva Lorenz revenue", charts.lorenz(L["x"], [v * 100 for v in L["y"]], height=240),
                  pd.DataFrame({"% pelanggan terkecil": [f"{x}%" for x in L["x"] if x % 10 == 0 or x == 99],
                                "% revenue kumulatif": [f"{nf(L['y'][x] * 100, 1)}%" for x in L["x"] if x % 10 == 0 or x == 99]}), src="data", key="lorenz")
        with c22:
            tiles(D["concentration"], cls="c12")
    takeaway("Kehilangan satu pelanggan besar langsung terasa: 1% pelanggan memegang 31% revenue, dan <em>1.443 pelanggan At Risk</em> adalah target retensi utama.")
    source("K-Means Spark MLlib, k = 4 (silhouette 0,53) · P(beli 90 hari) dari Random Forest · retensi kohort pelanggan baru Jan 2010–Nov 2011")

    block_head("Diagnostic · Faktor Eksternal", "World Bank · ECB · Holidays", "Jarak menentukan pasar; <em>kurs GBP tidak</em>.",
               "Gravity model menjelaskan jumlah pelanggan per negara dari populasi digital, GDP per kapita, dan <b>jarak dari London</b> (World Bank); kurs dan hari libur diuji terpisah.")
    g = D["gravity"]
    c1, c2 = st.columns([7, 5], gap="medium")
    with c1:
        phead(1, "Gravity model · World Bank (R² 0,55, n = 36 negara)")
        k = g["coef"]
        fig = charts.hbar([x["name"] for x in k], [x["value"] for x in k], [C["neg"] if x["value"] < 0 else C["blue"] for x in k],
                          [signed(x["value"]) for x in k], xrange=[-1, 1])
        chart("Koefisien = elastisitas", fig, pd.DataFrame({"Variabel": [x["name"] for x in k], "Elastisitas": [signed(x["value"]) for x in k]}),
              slide="09", sub="Ketiganya signifikan (p ≤ 0,02).", key="coef")
        cs = g["countries"]
        names = [f'{x["name"]}  {nf(x["actual"])} vs {nf(x["predicted"], 1 if x["predicted"] % 1 else 0)}' for x in cs]
        chart("Pelanggan aktual vs prediksi model", charts.dumbbell(names, [x["actual"] for x in cs], [x["predicted"] for x in cs], height=340),
              pd.DataFrame({"Negara": [x["name"] for x in cs], "Pelanggan aktual": [x["actual"] for x in cs], "Prediksi model": [nf(x["predicted"], 1) for x in cs]}),
              slide="09", key="gravity")
    with c2:
        phead(2, "Faktor lain yang diuji")
        card("Kurs GBP · ECB · tidak signifikan", f'<div class="tile" style="background:none;padding:0"><div class="v">r = 0,04</div><div class="tx">{esc(D["fx"]["detail"])}</div></div>', slide="09")
        e = D["holidays"]["events"]
        fig = charts.hbar([x["name"] for x in e], [x["value"] for x in e], [C["blue"] if x["value"] < 0.7 else C["grey"] for x in e],
                          [nf(x["value"], 2) + "×" for x in e], xrange=[0, 1.25])
        chart("Hari libur · UK holidays", fig, pd.DataFrame({"Hari libur": [x["name"] for x in e], "Revenue minggu itu vs sekitarnya": [nf(x["value"], 2) + "×" for x in e]}),
              slide="09", sub="−19% revenue minggu bank holiday vs minggu sekitarnya; toko tutup di 17 dari 17 bank holiday.", key="holiday")
        p = D["priceTier"]
        fig = charts.vbar(p["prices"], p["qty"], [C["blue"]] + [C["grey"]] * (len(p["qty"]) - 1), [str(q) for q in p["qty"]], height=200)
        chart("Tier harga grosir · 32 vs 6", fig, pd.DataFrame({"Harga per unit": p["prices"], "Median qty per baris": p["qty"]}),
              slide="09", sub="Bukan elastisitas: " + p["detail"], key="price")
    takeaway("Prioritaskan pasar dekat yang masih di bawah potensi (<em>Netherlands, Ireland, Belgium</em>); kurs GBP tidak perlu menjadi alasan menunda ekspansi Eurozone.")
    source("World Bank WDI 2010–2011 · ECB euro reference rates · UK bank holidays 2009–2011 (library holidays) · tier harga: White Hanging Heart T-Light Holder")


# ---------------------------------------------------------------- Predictive (slides 10, 11)
def predictive(D: dict, R: dict) -> None:
    block_head("Predictive · Forecast Revenue &amp; Demand", "Level 3 · Foresight", "Peak 2011 bisa diramal dari data s.d. Agustus, <em>galat 12,1%</em>.",
               "Semua model diuji jujur: <b>dilatih hanya dengan data sampai 29 Agustus 2011</b>, lalu meramal 13 minggu peak season yang belum pernah dilihat model.")
    c1, c2 = st.columns([7, 5], gap="medium")
    with c1:
        phead(1, "Backtest revenue mingguan · Sep–Nov 2011")
        w = R["weekly_sep_nov_2011"]
        labels = [f"{date.fromisoformat(d).day} {MONTHS[date.fromisoformat(d).month - 1]}" for d in w["labels"]]
        peak = w["revenue"].index(max(w["revenue"]))
        fig = charts.lines(labels, [("Aktual", w["revenue"], C["blue"], [gbp(v) for v in w["revenue"]])], height=300, yrange=[100000, 420000],
                           annotate=(labels[peak], w["revenue"][peak], f"Puncak aktual {gbp(w['revenue'][peak])}"), legend=False)
        fig.update_traces(mode="lines+markers", marker=dict(size=8, line=dict(color="#ffffff", width=2)), selector=dict(name="Aktual"))
        fig.update_yaxes(tickvals=[100000, 200000, 300000, 400000], ticktext=["£100 rb", "£200 rb", "£300 rb", "£400 rb"])
        chart("Revenue mingguan aktual (£)", fig, pd.DataFrame({"Minggu mulai": [l + " 2011" for l in labels], "Revenue net aktual": [gbp(v) for v in w["revenue"]]}), src="data",
              sub="Puncak aktual £369 rb · ratio £359 rb. Garis prediksi model tidak dicetak angkanya di deck, jadi di sini hanya aktual.", key="weekly")
        rows = [[f'<b style="color:{C["blue"]}">{m["model"]}</b>' if m.get("best") else m["model"], f"<b>{m['wape']}</b>", m["bias"], m["note"]] for m in D["backtestModels"]]
        card("Akurasi model (WAPE)", table(["Model", "WAPE", "Bias total", "Catatan"], rows, right=(1, 2)), slide="10")
    with c2:
        phead(2, "13 minggu ke depan (Des 2011 – Feb 2012)")
        f = D["forecast13"]
        fig = charts.vbar(f["labels"], f["values"], [C["blue_soft"] if i in (2, 3) else C["blue"] for i in range(13)], [str(v) for v in f["values"]],
                          height=240, hover=[f"£{v} rb" for v in f["values"]])
        chart("Ramalan revenue mingguan (£ rb)", fig, pd.DataFrame({"Minggu mulai": f["labels"] + ["Total"], "Ramalan": [f"£{v} rb" for v in f["values"]] + [f["total"]]}),
              slide="10", sub="Total 13 minggu: £1,77 jt. Dua minggu terang = toko tutup Natal.", key="forecast")
        phead(3, "Demand per SKU · Spark GBTRegressor")
        s = D["skuWape"]
        fig = charts.hbar([x["model"] for x in s], [x["value"] for x in s], [C["blue"]] + [C["grey"]] * (len(s) - 1), [nf(x["value"], 1) + "%" for x in s], xrange=[0, 380])
        chart("Galat total 13 minggu per SKU (WAPE)", fig, pd.DataFrame({"Model": [x["model"] for x in s], "WAPE": [nf(x["value"], 1) + "%" for x in s]}),
              slide="10", sub="47,5% untuk Spark GBT, turun dari 59,2% (seasonal naive). " + D["skuNote"], key="skuwape")
    takeaway("Model sederhana menang untuk total revenue; ML dipakai di tempat ia unggul (ratusan SKU sekaligus), dan <em>galatnya menjadi dasar safety stock</em>.")
    source("WAPE = Σ|aktual − prediksi| ÷ Σ aktual · forward = seasonal ratio dilatih ulang s.d. 28 Nov 2011 · SARIMAX diuji lalu ditolak (forecast meledak)")

    block_head("Predictive · Churn &amp; CLV", "Spark MLlib · BG/NBD", "Random Forest mengenali pelanggan yang kembali, <em>AUC 0,80</em>.")
    c1, c2 = st.columns(2, gap="medium")
    with c1:
        phead(1, "Akan belanja lagi dalam 90 hari? (AUC ROC)")
        a = D["auc"]
        fig = charts.hbar([x["model"] for x in a], [x["value"] for x in a], [C["blue"]] + [C["grey"]] * (len(a) - 1), [nf(x["value"], 3) for x in a], xrange=[0, 1.05])
        chart("AUC ROC per model", fig, pd.DataFrame({"Model": [x["model"] for x in a], "AUC ROC": [nf(x["value"], 3) for x in a]}), slide="11",
              sub="Semua model hampir setara; BG/NBD yang sederhana sudah kuat, tapi menganggap pembeli 1× selalu aktif, jadi risiko churn memakai Random Forest.", key="auc")
        phead(2, "Lift per desil skor (D1 = paling yakin kembali)")
        l = D["lift"]
        fig = charts.vbar(l["labels"], l["values"], [C["blue"] if v > 1 else C["grey"] for v in l["values"]], [nf(v, 1) + "×" for v in l["values"]],
                          height=240, yrange=[0, 2.4], ref=(1, "acak (1,0×)"))
        chart("Lift vs acak (1,0×)", fig, pd.DataFrame({"Desil": l["labels"], "Lift": [nf(v, 1) + "×" for v in l["values"]]}), slide="11", sub="D1 kembali 2,1× rata-rata.", key="lift")
    with c2:
        phead(3, "Customer Lifetime Value · 52 minggu")
        clv = D["clv"]
        total = sum(c["totalNum"] for c in clv)
        bar = "".join(f'<div style="flex:{c["totalNum"]};background:{[C["blue"], C["blue_soft"], "#c4d4f6", C["grey"]][i]};color:{"#fff" if i == 0 else C["ink"]}">'
                      f'{c["total"] if c["totalNum"] / total > 0.12 else ""}</div>' for i, c in enumerate(clv))
        rows = [[c["segment"], c["customers"], c["p90"], f"<b>{c['total']}</b>", c["perCust"]] for c in clv]
        card("Total CLV", f'<div class="big" style="font-size:64px">{D["clvTotal"]}</div><p class="csub">BG/NBD + Gamma-Gamma: total nilai 5.814 pelanggan ber-ID untuk 52 minggu ke depan.</p>'
             f'<div class="seg-bar">{bar}</div><div style="margin-top:14px">{table(["Segmen", "Pelanggan", "P(beli 90 hr)", "CLV total", "CLV median"], rows, right=(1, 2, 3, 4))}</div>'
             f'<p class="note">{esc(D["clvNote"])}</p>', slide="11")
    takeaway("Skor churn (Random Forest) dan nilai pelanggan (BG/NBD) menjadi input optimizer kampanye: yang dihubungi ditentukan <em>risiko × nilai</em>, bukan segmen saja.")


# ---------------------------------------------------------------- Prescriptive (slides 12, 13, 14)
def _reset_newsvendor(cu: float, co: float) -> None:
    st.session_state["cu"], st.session_state["co"] = cu, co


def prescriptive(D: dict, R: dict) -> None:
    block_head("Prescriptive · Kebijakan Stok", "Level 4 · Optimization", "Service level optimal 73%: stok lebih ramping, <em>modal −£415 rb</em>.",
               "Model newsvendor menimbang margin yang hilang saat kehabisan stok (Cu) terhadap biaya kelebihan stok (Co); kebijakan <b>dipilih di fold validasi</b>, lalu diuji di peak 2011.")
    nv = D["newsvendor"]
    c1, c2 = st.columns([4, 8], gap="medium")
    with c1:
        with st.container(border=True):
            st.html('<div class="card-head"><div><div class="ctitle">Model newsvendor · simulator</div><div class="csub">s* = Cu / (Cu + Co)</div></div>'
                    '<div class="tools"><span class="src deck">Rumus deck · slide 12</span></div></div>')
            st.session_state.setdefault("cu", nv["cu"])
            st.session_state.setdefault("co", nv["co"])
            cu = st.slider("Cu · margin hilang per £", 0.05, 1.0, step=0.005, key="cu", format="%.3f")
            co = st.slider("Co · biaya kelebihan stok per £", 0.05, 1.0, step=0.005, key="co", format="%.3f")
            s_star = cu / (cu + co)
            st.metric("Service level optimal s*", f"{nf(s_star * 100)}%")
            st.caption(f"Kehabisan stok {nf(cu / co, 1)}× lebih mahal dari kelebihan stok, jadi stok ditambah sampai peluang cukupnya {nf(s_star * 100)}%. "
                       "Nilai awal dari deck: Cu = 0,45, Co = 0,165 (30% HPP × 55%).")
            st.button("Kembalikan ke nilai deck", on_click=_reset_newsvendor, args=(nv["cu"], nv["co"]))
    with c2:
        phead(1, "Backtest peak Sep–Nov 2011 · 696 SKU")
        pol = D["policies"]
        rows = [[p["policy"], p["costVal"], p["costTest"], p["fill"], p["stockout"], p["stock"], p["status"]] for p in pol]
        best = next(i for i, p in enumerate(pol) if p.get("best"))
        card("Kebijakan stok", table(["Kebijakan", "Biaya validasi", "Biaya test", "Fill rate", "SKU habis", "Nilai stok", "Status"], rows, right=(1, 2, 3, 4, 5), hl=(best,)), slide="12")
        st.html('<div class="actions3">' + "".join(f'<div class="action{" focus" if i < 2 else ""}"><div class="nm" style="color:{C["blue"] if i < 2 else C["ink"]}">{o["title"]}</div>'
                                                 f'<div class="sp">{o["text"]}</div></div>' for i, o in enumerate(D["policyOutcomes"])) + "</div>")
        sp = D["stockPlan"]
        card("Rencana 13 minggu ke depan (Des 2011 – Feb 2012)", table(["Produk", "Unit", "Nilai"], [[x["name"], x["units"], f"<b>{x['value']}</b>"] for x in sp["items"]], right=(1, 2)) +
             f'<div style="display:flex;align-items:baseline;gap:14px;margin-top:10px"><span class="big" style="font-size:40px">{sp["total"]}</span><span class="note">{sp["note"]}</span></div>', slide="12")
    takeaway("Pilih ensemble dengan service level 73%: biaya total turun £7,3 rb dan <em>modal stok £415 rb lebih kecil</em>; gantinya fill rate turun ke 82,9%.")
    source("Kebijakan dipilih di fold validasi Jun–Agu 2011, diuji di peak Sep–Nov 2011 · SF = safety factor · margin 45% dan biaya kelebihan stok 30% HPP = asumsi")

    cp = D["campaign"]
    block_head("Prescriptive · Kampanye Retensi", "Multiple-choice knapsack", "Budget £15 rb, ekspektasi profit <em>£78,7 rb per tahun</em>.",
               "Optimizer memilih <b>maksimal satu aksi per pelanggan</b> (email, voucher, atau telepon) untuk memaksimalkan ekspektasi profit tanpa melewati budget.")
    c1, c2 = st.columns([4, 8], gap="medium")
    with c1:
        card("ROI kampanye retensi", f'<div class="big">{cp["roi"]}</div><p class="csub">£78,7 rb ekspektasi profit tambahan per tahun dari biaya £15.000.</p>'
             '<div class="grid" style="gap:10px;margin-top:10px">' + "".join(f'<div class="c4 tile" style="padding:10px 12px"><div class="ctitle">{k}</div><b>{v}</b></div>'
                                                                          for k, v in (("Budget", cp["budget"]), ("Pelanggan", cp["customers"]), ("Biaya/plg", cp["costPer"]))) +
             '</div><p class="note">333 telepon ditujukan ke segmen At Risk.</p>', slide="13", focus=True)
    with c2:
        st.html('<div class="actions3">' + "".join(
            f'<div class="action{" focus" if i == 0 else ""}"><div class="nm">{a["name"]}</div><div class="sp">{a["spend"]} · {a["gain"]}</div><div class="ct">{a["count"]}</div>'
            f'<div class="sp">{a["desc"]}</div><div class="sp" style="margin-top:8px;font-weight:700">PORSI BUDGET {a["share"]}%</div><div class="meter"><i style="width:{a["share"]}%"></i></div></div>'
            for i, a in enumerate(cp["actions"])) + "</div>")
        phead(2, "Cara optimizer menghitung ekspektasi profit per pelanggan")
        ops = ["×", "×", "×", "−", "="]
        st.html('<div class="formula">' + "".join(f'<div class="f{" res" if i == len(cp["formula"]) - 1 else ""}"><b>{f[0]}</b><span>{f[1]}</span></div>' +
                                                (f'<span class="op">{ops[i]}</span>' if i < len(ops) else "") for i, f in enumerate(cp["formula"])) + "</div>")
        st.html('<div class="actions3">' + "".join(f'<div class="tile"><div class="decision" style="border:0;padding:0"><div class="num">{i + 1}</div><h3>{l["title"]}</h3><p>{l["text"]}</p></div></div>'
                                                 for i, l in enumerate(cp["lessons"])) + "</div>")
    takeaway("Budget kecil paling efektif untuk <em>telepon ke pelanggan bernilai tinggi yang berisiko</em>; diskon massal membuang uang ke pelanggan yang tetap akan membeli.")
    source("Asumsi: efek email +2%, voucher +8%, telepon +15%; biaya telepon £20, email £0,10, voucher 10% · 5.814 pelanggan ber-ID")

    block_head("Prescriptive · Pasar, Bundle &amp; Kalender", "World Bank · FP-Growth", "Garap pasar dekat, tawarkan bundle, <em>mulai pre-season Agustus</em>.")
    c1, c2, c3 = st.columns(3, gap="medium")
    with c1:
        phead(1, "Pasar di bawah potensi")
        mk = D["markets"]
        fig = charts.hbar([x["name"] for x in mk], [x["value"] for x in mk], [C["blue"] if x["name"] in ("Netherlands", "Ireland", "Belgium") else C["grey"] for x in mk],
                          [x["label"] for x in mk], xrange=[0, 42])
        chart("Potensi per tahun (£ rb)", fig, pd.DataFrame({"Negara": [x["name"] for x in mk], "Potensi per tahun": [x["label"] for x in mk]}), slide="14",
              sub="+29 pelanggan potensial di Netherlands ≈ £33 rb per tahun. Biru = pasar dekat yang direkomendasikan.", key="markets")
        card("Pasar baru (pelanggan potensial)", table(["Negara", "Pelanggan", "Potensi"], [[m["name"], m["cust"], m["value"]] for m in D["marketsNew"]], right=(1, 2)) +
             '<p class="note">Pakai untuk memilih negara uji coba, bukan target pasti.</p>', slide="14")
    with c2:
        phead(2, "Bundle “sering dibeli bersama”")
        card("≈ £25 rb per tahun", table(["Aturan", "Confidence", "Lift", "Nilai/thn"], [[b["rule"], b["conf"], b["lift"], f"<b>{b['value']}</b>"] for b in D["bundles"]], right=(1, 2, 3)) +
             f'<p class="note">{esc(D["bundleNote"])}</p>', slide="14", sub="dari 15 bundle teratas (konversi 5%)")
    with c3:
        phead(3, "Kalender promosi")
        s = D["seasonIndex"]
        cal = "".join(f'<div class="{"peak" if 8 <= i <= 10 else "pre" if i == 7 else ""}"><b>{m}</b>{nf(s["values"][i], 2)}×</div>' for i, m in enumerate(s["labels"]))
        acts = "".join(f'<div class="src-item"><span class="nm">{c["when"]}</span><span class="ds">{c["what"]}</span></div>' for c in D["calendarActions"])
        card("Indeks musiman per bulan", f'<div class="cal">{cal}</div><div class="list" style="margin-top:14px">{acts}</div>', slide="14")
    takeaway("Tiga langkah pendukung setelah retensi dan stok: prospek Netherlands–Ireland–Belgium, widget “sering dibeli bersama”, dan <em>pre-season di bulan Agustus</em>.")


# ---------------------------------------------------------------- Dampak (slide 16) and Cek data
def dampak(D: dict, R: dict) -> None:
    block_head("Dampak · Keputusan", "#DataJadiKeputusan", "Lima keputusan yang <em>direkomendasikan</em>.")
    st.html('<div class="decisions">' + "".join(f'<div class="decision"><div class="num">{i + 1}</div><h3>{d["title"]}</h3><p>{d["text"]}</p></div>'
                                              for i, d in enumerate(D["decisions"])) + "</div>")


def cek(D: dict, R: dict) -> None:
    checks = R["checks"]
    same = sum(c["status"] == "sama" for c in checks)
    block_head("Cek data · Deck vs data mentah", "UCI Online Retail II", f"Angka deck dihitung ulang dari file UCI: <em>{same} dari {len(checks)} sama persis</em>.",
               "File <b>online_retail_II.xlsx</b> (UCI dataset 502, 1.067.371 baris) diolah ulang dengan pandas. Grafik bertanda <span class=\"src data\">Dihitung ulang · data UCI</span> "
               "memakai hasil ini; grafik bertanda <span class=\"src deck\">Deck</span> memakai angka yang tercetak di pitch deck. Angka model (forecast, churn, CLV, optimasi) tidak dilatih ulang.")
    only_diff = st.toggle("Tampilkan hanya yang selisih", value=False)
    rows = [[esc(c["metric"]), esc(c["deck"]), f"<b>{esc(c['recomputed'])}</b>",
             f'<span class="status {"ok" if c["status"] == "sama" else "diff"}">{c["status"]}</span>', esc(c.get("note", ""))]
            for c in checks if not only_diff or c["status"] != "sama"]
    card("Deck vs dihitung ulang", table(["Metrik", "Deck", "Dihitung ulang", "Status", "Catatan"], rows, right=(1, 2)), src="data")
    st.caption("Definisi yang dipakai agar cocok dengan deck: revenue net = Quantity × Price termasuk pembatalan (invoice “C”); Tahun-1 = Des 2009–Nov 2010, "
               "Tahun-2 = Des 2010–Nov 2011; produk dihitung per StockCode huruf besar; jam order = baris terakhir invoice; minggu = Senin–Minggu.")
