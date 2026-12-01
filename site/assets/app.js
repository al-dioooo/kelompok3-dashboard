/* Dashboard logic: renders DECK (printed deck values) and RECOMPUTED (raw UCI data). */
(function () {
  "use strict";
  const D = window.DECK, R = window.RECOMPUTED;
  const C = { blue: "#1e5bd8", blueSoft: "#8fb0ee", grey: "#8a909b", ink: "#16181d", muted: "#5c6066",
              line: "#d9dce2", grid: "#eceef2", neg: "#b42318", surface: "#ffffff" };

  // ---------- formatting (Indonesian: 1.067.371 and 9,16) ----------
  const nf = (v, d = 0) => Number(v).toLocaleString("id-ID", { minimumFractionDigits: d, maximumFractionDigits: d });
  const gbp = (v) => Math.abs(v) >= 1e6 ? `£${nf(v / 1e6, 2)} jt` : Math.abs(v) >= 1e3 ? `£${nf(v / 1e3, 1)} rb` : `£${nf(v)}`;
  const gbpAxis = (v) => v === 0 ? "£0" : Math.abs(v) >= 1e6 ? `£${nf(v / 1e6, 1)} jt` : `£${nf(v / 1e3)} rb`;
  const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  const $ = (id) => document.getElementById(id);
  const html = (id, s) => { const el = $(id); if (el) el.innerHTML = s; };
  const table = (head, rows, opts = {}) => {
    const right = opts.right || [];
    const th = head.map((h, i) => `<th class="${right.includes(i) ? "r" : ""}">${esc(h)}</th>`).join("");
    const tr = rows.map((r, ri) => `<tr class="${(opts.hl || []).includes(ri) ? "hl" : ""}">` +
      r.map((c, i) => `<td class="${right.includes(i) ? "r" : ""}">${c}</td>`).join("") + "</tr>").join("");
    return `<table><thead><tr>${th}</tr></thead><tbody>${tr}</tbody></table>`;
  };

  // ---------- shared ECharts pieces (dataviz specs: thin marks, hairline grid, 4px data-end) ----------
  const FONT = "Manrope, system-ui, sans-serif";
  const axisCommon = { axisLine: { lineStyle: { color: C.line } }, axisTick: { show: false },
                       axisLabel: { color: C.muted, fontFamily: FONT, fontSize: 12 },
                       splitLine: { lineStyle: { color: C.grid, type: "solid", width: 1 } } };
  const tooltip = (extra = {}) => Object.assign({ backgroundColor: "#fff", borderColor: C.line, borderWidth: 1,
    textStyle: { color: C.ink, fontFamily: FONT, fontSize: 13 }, extraCssText: "box-shadow:0 4px 14px rgba(22,24,29,.08);border-radius:10px;" }, extra);
  const legend = (data) => ({ data, top: 0, left: 0, icon: "roundRect", itemWidth: 14, itemHeight: 8,
    textStyle: { color: C.muted, fontFamily: FONT, fontSize: 12 } });
  const base = (o) => Object.assign({ textStyle: { fontFamily: FONT }, animationDuration: 500 }, o);
  const vbar = (r = 4) => [r, r, 0, 0];
  const hbarEnd = (v) => v < 0 ? [4, 0, 0, 4] : [0, 4, 4, 0];
  const tipLabel = (formatter, pos = "right") => ({ show: true, position: pos, color: C.ink, fontFamily: FONT, fontSize: 12, fontWeight: 600, formatter });
  const refLine = (axis, value, text) => ({ silent: true, symbol: "none", lineStyle: { color: C.muted, type: "solid", width: 1 },
    label: { formatter: text, color: C.muted, fontFamily: FONT, fontSize: 11, position: axis === "x" ? "end" : "insideEndTop" },
    data: [axis === "x" ? { xAxis: value } : { yAxis: value }] });

  // Horizontal bar chart (ranked, one series, emphasis colours per bar).
  function hbar({ names, values, colors, label, xFmt, nameWidth = 210, max, xMin }) {
    return base({
      grid: { left: 8, right: 70, top: 6, bottom: 6, containLabel: true },
      tooltip: tooltip({ trigger: "item", formatter: (p) => `${esc(names[p.dataIndex])}<br><b>${label(p.dataIndex)}</b>` }),
      xAxis: Object.assign({ type: "value", max, min: xMin, axisLabel: { show: false } }, { splitLine: { show: false } }),
      yAxis: Object.assign({}, axisCommon, { type: "category", inverse: true, data: names,
        axisLabel: { color: C.ink, fontFamily: FONT, fontSize: 12, width: nameWidth, overflow: "truncate" }, axisLine: { show: false } }),
      series: [{ type: "bar", barMaxWidth: 18,
        data: values.map((v, i) => ({ value: v, itemStyle: { color: colors[i], borderRadius: hbarEnd(v) }, label: { position: "right" } })),  // negatives: label sits just right of the zero line
        label: tipLabel((p) => label(p.dataIndex)), labelLayout: { hideOverlap: false },
        markLine: xMin < 0 ? { silent: true, symbol: "none", label: { show: false }, lineStyle: { color: C.muted, type: "solid", width: 1 }, data: [{ xAxis: 0 }] } : undefined }],
    });
  }

  // ---------- chart registry: each entry gives an option and its table-view twin ----------
  const inBoth = new Set(["WHITE HANGING HEART T-LIGHT HOLDER", "JUMBO BAG RED RETROSPOT", "SMALL POPCORN HOLDER", "ASSORTED COLOUR BIRD ORNAMENT"]);
  const CHARTS = {
    monthly() {
      const m = R.monthly;
      const last = m.tahun2.length - 1;
      return {
        option: base({
          grid: { left: 8, right: 16, top: 34, bottom: 4, containLabel: true }, legend: legend(["Tahun-1", "Tahun-2"]),
          tooltip: tooltip({ trigger: "axis", axisPointer: { type: "line", lineStyle: { color: C.line } },
            formatter: (ps) => `<b>${ps[0].axisValue}</b><br>` + ps.map((p) => `${p.marker}${p.seriesName}: <b>${gbp(p.value)}</b>`).join("<br>") }),
          xAxis: Object.assign({}, axisCommon, { type: "category", data: m.labels, boundaryGap: false, splitLine: { show: false } }),
          yAxis: Object.assign({}, axisCommon, { type: "value", axisLabel: Object.assign({}, axisCommon.axisLabel, { formatter: gbpAxis }) }),
          series: [
            { name: "Tahun-1", type: "line", data: m.tahun1, lineStyle: { width: 2, color: C.grey }, itemStyle: { color: C.grey }, symbol: "none" },
            { name: "Tahun-2", type: "line", data: m.tahun2, lineStyle: { width: 2, color: C.blue }, itemStyle: { color: C.blue, borderColor: C.surface, borderWidth: 2 },
              symbol: "circle", symbolSize: 9, showSymbol: false,
              markPoint: { symbol: "circle", symbolSize: 10, itemStyle: { color: C.blue, borderColor: "#fff", borderWidth: 2 },
                label: { show: true, position: "left", distance: 10, formatter: `Nov 2011: ${gbp(m.tahun2[last])}`, color: C.ink, fontWeight: 700, fontFamily: FONT,
                  backgroundColor: "#fff", borderColor: C.blue, borderWidth: 1.5, borderRadius: 8, padding: [5, 8] },
                data: [{ coord: [last, m.tahun2[last]] }] } },
          ],
        }),
        table: { head: ["Bulan", "Tahun-1 (Des 09–Nov 10)", "Tahun-2 (Des 10–Nov 11)"], right: [1, 2],
                 rows: m.labels.map((l, i) => [l, gbp(m.tahun1[i]), gbp(m.tahun2[i])]) },
      };
    },
    funnel() {
      const f = D.funnel;
      const names = f.map((s, i) => s.step + (i ? `  (−${nf(f[i - 1].rows - s.rows)})` : "")), values = f.map((s) => s.rows);
      const label = (i) => nf(values[i]);
      return { option: hbar({ names, values, colors: values.map((_, i) => i === values.length - 1 ? C.blue : C.grey), label, nameWidth: 260, max: 1.2e6 }),
               table: { head: ["Langkah", "Baris (deck)", "Dibuang", "Baris (dihitung ulang)"], right: [1, 2, 3],
                        rows: f.map((s, i) => [s.step, nf(s.rows), i ? "−" + nf(f[i - 1].rows - s.rows) : "—", nf(R.funnel[i].rows)]) } };
    },
    toprev() {
      const t = D.topRevenue;
      return { option: hbar({ names: t.map((x) => x.name), values: t.map((x) => x.value), colors: t.map((x) => inBoth.has(x.name) ? C.blue : C.grey),
                              label: (i) => `${t[i].label}  ·  ${t[i].rank}`, max: 420 }),
               table: { head: ["#", "Produk", "Revenue net", "Peringkat qty"], right: [2], rows: t.map((x, i) => [i + 1, esc(x.name), x.label, x.rank]) } };
    },
    topqty() {
      const t = D.topQty;
      return { option: hbar({ names: t.map((x) => x.name), values: t.map((x) => x.value), colors: t.map((x) => inBoth.has(x.name) ? C.blue : C.grey),
                              label: (i) => `${t[i].label}  ·  ${t[i].rank}`, max: 140 }),
               table: { head: ["#", "Produk", "Unit net", "Peringkat revenue"], right: [2], rows: t.map((x, i) => [i + 1, esc(x.name), x.label, x.rank]) } };
    },
    season() {
      const s = D.seasonIndex;
      const color = (i) => i >= 8 && i <= 10 ? C.blue : i === 7 ? C.blueSoft : C.grey;
      const labelled = new Set([1, 8, 9, 10]);
      return {
        option: base({
          grid: { left: 8, right: 16, top: 24, bottom: 4, containLabel: true },
          tooltip: tooltip({ trigger: "item", formatter: (p) => `${p.name}${p.dataIndex === 7 ? " (pre-season)" : ""}<br><b>${nf(p.value, 2)}×</b> rata-rata` }),
          xAxis: Object.assign({}, axisCommon, { type: "category", data: s.labels, splitLine: { show: false } }),
          yAxis: Object.assign({}, axisCommon, { type: "value", max: 2, axisLabel: Object.assign({}, axisCommon.axisLabel, { formatter: (v) => nf(v, 1) }) }),
          series: [{ type: "bar", barMaxWidth: 24, data: s.values.map((v, i) => ({ value: v, itemStyle: { color: color(i), borderRadius: vbar() } })),
            label: { show: true, position: "top", color: C.ink, fontFamily: FONT, fontWeight: 700, fontSize: 12,
                     formatter: (p) => labelled.has(p.dataIndex) ? nf(p.value, 2) : "" },
            markLine: refLine("y", 1, "rata-rata") }],
        }),
        table: { head: ["Bulan", "Indeks (deck)", "Indeks (dihitung ulang)"], right: [1, 2],
                 rows: s.labels.map((l, i) => [l, nf(s.values[i], 2), nf(R.season_index[String(i + 1)], 2)]) },
      };
    },
    hour() {
      const h = D.ordersByHour, peak = h.values.indexOf(Math.max(...h.values));
      const colors = h.values.map((_, i) => i === peak ? C.blue : (i >= 3 && i <= 8 ? C.blueSoft : C.grey));
      return { option: hbar({ names: h.labels, values: h.values, colors, label: (i) => nf(h.values[i]), nameWidth: 50, max: 7600 }),
               table: { head: ["Jam (UTC)", "Order"], right: [1], rows: h.labels.map((l, i) => [l, nf(h.values[i])]) } };
    },
    weekday() {
      const w = R.orders_by_weekday, max = Math.max(...w.orders);
      return {
        option: base({
          grid: { left: 4, right: 4, top: 22, bottom: 4, containLabel: true },
          tooltip: tooltip({ trigger: "item", formatter: (p) => `${p.name}<br><b>${nf(p.value)} order</b>` }),
          xAxis: Object.assign({}, axisCommon, { type: "category", data: w.labels, splitLine: { show: false } }),
          yAxis: Object.assign({}, axisCommon, { type: "value", show: false }),
          series: [{ type: "bar", barMaxWidth: 24, data: w.orders.map((v) => ({ value: v, itemStyle: { color: v === max ? C.blue : C.grey, borderRadius: vbar() } })),
            label: { show: true, position: "top", color: C.ink, fontFamily: FONT, fontSize: 11, fontWeight: 600,
                     formatter: (p) => p.value === max || p.dataIndex === 5 ? nf(p.value) : "" } }],
        }),
        table: { head: ["Hari", "Order (Des 2009–Des 2011)"], right: [1], rows: w.labels.map((l, i) => [l, nf(w.orders[i])]) },
      };
    },
    bridge() {
      const b = D.bridge;
      return { option: hbar({ names: b.map((x) => x.factor), values: b.map((x) => x.value),
                              colors: b.map((x) => x.value < 0 ? C.neg : C.blue), label: (i) => b[i].label + (b[i].note ? " · " + b[i].note : ""), nameWidth: 180, max: 480, xMin: -480 }),
               table: { head: ["Faktor", "Kontribusi"], right: [1], rows: b.map((x) => [x.factor, x.label]).concat([["<b>Total</b>", "<b>+£174,8 rb</b>"]]) } };
    },
    flow() {
      const f = D.flow;
      return { option: hbar({ names: f.map((x) => `${x.group} (${x.customers})`), values: f.map((x) => x.value),
                              colors: f.map((x) => x.value < 0 ? C.neg : C.blue), label: (i) => f[i].label, nameWidth: 230, max: 1900, xMin: -1900 }),
               table: { head: ["Kelompok", "Pelanggan", "Perubahan revenue"], right: [1, 2], rows: f.map((x) => [x.group, x.customers, x.label]) } };
    },
    segments() {
      const s = D.segments;
      const bar = (name, key, color) => ({ name, type: "bar", barMaxWidth: 24, barGap: "10%", data: s.map((x) => x[key]),
        itemStyle: { color, borderRadius: vbar() }, label: { show: true, position: "top", color: C.ink, fontFamily: FONT, fontWeight: 700, fontSize: 12, formatter: "{c}%" } });
      return {
        option: base({
          grid: { left: 4, right: 4, top: 40, bottom: 4, containLabel: true }, legend: legend(["% pelanggan", "% revenue"]),
          tooltip: tooltip({ trigger: "axis", axisPointer: { type: "shadow", shadowStyle: { color: "rgba(30,91,216,.05)" } },
            formatter: (ps) => `<b>${ps[0].axisValue}</b><br>` + ps.map((p) => `${p.marker}${p.seriesName}: <b>${p.value}%</b>`).join("<br>") }),
          xAxis: Object.assign({}, axisCommon, { type: "category", data: s.map((x) => x.name), axisLabel: { color: C.ink, fontFamily: FONT, fontWeight: 700 }, splitLine: { show: false } }),
          yAxis: Object.assign({}, axisCommon, { type: "value", max: 85, show: false }),
          series: [bar("% pelanggan", "pctCust", C.grey), bar("% revenue", "pctRev", C.blue)],
        }),
        table: { head: ["Segmen", "% pelanggan", "% revenue"], right: [1, 2], rows: s.map((x) => [x.name, x.pctCust + "%", x.pctRev + "%"]) },
      };
    },
    cohort() {
      const c = R.cohort;
      const line = (name, data, color) => ({ name, type: "line", data, symbol: "circle", symbolSize: 8, showSymbol: false,
        lineStyle: { width: 2, color }, itemStyle: { color, borderColor: C.surface, borderWidth: 2 },
        endLabel: { show: true, formatter: (p) => nf(p.value, 0) + "%", color: C.ink, fontFamily: FONT, fontWeight: 700, fontSize: 12 } });
      return {
        option: base({
          grid: { left: 4, right: 44, top: 34, bottom: 4, containLabel: true }, legend: legend(["kohort Des 2009", "pelanggan baru"]),
          tooltip: tooltip({ trigger: "axis", formatter: (ps) => `<b>Bulan ke-${ps[0].dataIndex + 1}</b><br>` + ps.map((p) => `${p.marker}${p.seriesName}: <b>${nf(p.value, 1)}%</b>`).join("<br>") }),
          xAxis: Object.assign({}, axisCommon, { type: "category", data: c.labels, boundaryGap: false, splitLine: { show: false } }),
          yAxis: Object.assign({}, axisCommon, { type: "value", min: 0, max: 60, interval: 25, axisLabel: Object.assign({}, axisCommon.axisLabel, { formatter: "{value}%" }) }),
          series: [line("kohort Des 2009", c.kohort_des_2009, C.grey), line("pelanggan baru", c.pelanggan_baru, C.blue)],
        }),
        table: { head: ["Bulan ke-N", "Kohort Des 2009", "Pelanggan baru (Jan 2010–Nov 2011)"], right: [1, 2],
                 rows: c.labels.map((l, i) => [l, nf(c.kohort_des_2009[i], 1) + "%", nf(c.pelanggan_baru[i], 1) + "%"]) },
      };
    },
    lorenz() {
      const L = R.lorenz;
      const pts = L.x.map((x, i) => [x, L.y[i] * 100]);
      return {
        option: base({
          grid: { left: 4, right: 12, top: 12, bottom: 4, containLabel: true },
          tooltip: tooltip({ trigger: "axis", formatter: (ps) => { const p = ps.find((q) => q.seriesName === "Lorenz") || ps[0];
            return `${nf(p.value[0])}% pelanggan terkecil<br>memegang <b>${nf(p.value[1], 1)}%</b> revenue`; } }),
          xAxis: Object.assign({}, axisCommon, { type: "value", min: 0, max: 100, interval: 25, name: "% pelanggan (terkecil → terbesar)", nameLocation: "middle", nameGap: 24,
            nameTextStyle: { color: C.muted, fontFamily: FONT, fontSize: 11 }, axisLabel: Object.assign({}, axisCommon.axisLabel, { formatter: "{value}%" }) }),
          yAxis: Object.assign({}, axisCommon, { type: "value", min: 0, max: 100, interval: 25, axisLabel: Object.assign({}, axisCommon.axisLabel, { formatter: "{value}%" }) }),
          series: [
            { name: "Merata", type: "line", data: [[0, 0], [100, 100]], symbol: "none", lineStyle: { width: 1, color: C.grey }, silent: true, tooltip: { show: false } },
            { name: "Lorenz", type: "line", data: pts, symbol: "none", lineStyle: { width: 2, color: C.blue },
              markPoint: { symbol: "circle", symbolSize: 9, itemStyle: { color: C.blue, borderColor: "#fff", borderWidth: 2 },
                label: { show: true, position: "left", distance: 8, formatter: "1% teratas = 31%", color: C.ink, fontWeight: 700, fontFamily: FONT, fontSize: 12,
                  backgroundColor: "#fff", borderColor: C.blue, borderWidth: 1.5, borderRadius: 8, padding: [4, 7] },
                data: [{ coord: pts[99] }] } },
          ],
        }),
        table: { head: ["% pelanggan terkecil", "% revenue kumulatif"], right: [0, 1], rows: L.x.filter((x) => x % 10 === 0 || x === 99).map((x) => [x + "%", nf(L.y[x] * 100, 1) + "%"]) },
      };
    },
    coef() {
      const k = D.gravity.coef;
      return { option: hbar({ names: k.map((x) => `${x.name} · ${x.value > 0 ? "+" : "−"}${nf(Math.abs(x.value), 2)}`), values: k.map((x) => x.value),
                              colors: k.map((x) => x.value < 0 ? C.neg : C.blue), label: (i) => (k[i].value > 0 ? "+" : "−") + nf(Math.abs(k[i].value), 2), nameWidth: 200, max: 1, xMin: -1 }),
               table: { head: ["Variabel", "Elastisitas"], right: [1], rows: k.map((x) => [x.name, (x.value > 0 ? "+" : "−") + nf(Math.abs(x.value), 2)]) } };
    },
    gravity() {
      const g = D.gravity.countries;
      const names = g.map((x) => `${x.name}  ${nf(x.actual)} vs ${nf(x.predicted, x.predicted % 1 ? 1 : 0)}`);
      return {
        option: base({
          grid: { left: 8, right: 16, top: 34, bottom: 4, containLabel: true }, legend: legend(["prediksi model", "aktual"]),
          tooltip: tooltip({ trigger: "axis", axisPointer: { type: "shadow", shadowStyle: { color: "rgba(30,91,216,.05)" } },
            formatter: (ps) => `<b>${esc(g[ps[0].dataIndex].name)}</b><br>aktual: <b>${nf(g[ps[0].dataIndex].actual)}</b> pelanggan<br>prediksi: <b>${nf(g[ps[0].dataIndex].predicted, 1)}</b>` }),
          xAxis: Object.assign({}, axisCommon, { type: "value", min: 0, max: 120 }),
          yAxis: Object.assign({}, axisCommon, { type: "category", inverse: true, data: names, splitLine: { show: false }, axisLine: { show: false },
            axisLabel: { color: C.ink, fontFamily: FONT, fontSize: 12 } }),
          series: [
            { type: "custom", silent: true, tooltip: { show: false }, data: g.map((x, i) => [i, x.actual, x.predicted]),
              renderItem: (params, api) => { const a = api.coord([api.value(1), api.value(0)]), b = api.coord([api.value(2), api.value(0)]);
                return { type: "line", shape: { x1: a[0], y1: a[1], x2: b[0], y2: b[1] }, style: { stroke: C.line, lineWidth: 3 } }; }, z: 1 },
            { name: "prediksi model", type: "scatter", data: g.map((x) => x.predicted), symbolSize: 10, itemStyle: { color: C.grey, borderColor: "#fff", borderWidth: 2 }, z: 2 },
            { name: "aktual", type: "scatter", data: g.map((x) => x.actual), symbolSize: 11, itemStyle: { color: C.blue, borderColor: "#fff", borderWidth: 2 }, z: 3 },
          ],
        }),
        table: { head: ["Negara", "Pelanggan aktual", "Prediksi model"], right: [1, 2], rows: g.map((x) => [x.name, nf(x.actual), nf(x.predicted, 1)]) },
      };
    },
    holiday() {
      const e = D.holidays.events;
      return { option: hbar({ names: e.map((x) => x.name), values: e.map((x) => x.value), colors: e.map((x) => x.value < 0.7 ? C.blue : C.grey),
                              label: (i) => nf(e[i].value, 2) + "×", nameWidth: 150, max: 1.25 }),
               table: { head: ["Hari libur", "Revenue minggu itu vs sekitarnya"], right: [1], rows: e.map((x) => [x.name, nf(x.value, 2) + "×"]) } };
    },
    price() {
      const p = D.priceTier;
      return {
        option: base({
          grid: { left: 4, right: 4, top: 22, bottom: 4, containLabel: true },
          tooltip: tooltip({ trigger: "item", formatter: (q) => `Harga ${q.name}<br>median qty per baris: <b>${q.value}</b>` }),
          xAxis: Object.assign({}, axisCommon, { type: "category", data: p.prices, splitLine: { show: false } }),
          yAxis: Object.assign({}, axisCommon, { type: "value", show: false }),
          series: [{ type: "bar", barMaxWidth: 24, data: p.qty.map((v, i) => ({ value: v, itemStyle: { color: i === 0 ? C.blue : C.grey, borderRadius: vbar() } })),
            label: { show: true, position: "top", color: C.ink, fontFamily: FONT, fontWeight: 700, fontSize: 12 } }],
        }),
        table: { head: ["Harga per unit", "Median qty per baris"], right: [1], rows: p.prices.map((x, i) => [x, p.qty[i]]) },
      };
    },
    weekly() {
      const w = R.weekly_sep_nov_2011;
      const fmtDate = (s) => { const d = new Date(s + "T00:00:00"); return d.getDate() + " " + ["Jan", "Feb", "Mar", "Apr", "Mei", "Jun", "Jul", "Agu", "Sep", "Okt", "Nov", "Des"][d.getMonth()]; };
      const peak = w.revenue.indexOf(Math.max(...w.revenue));
      return {
        option: base({
          grid: { left: 8, right: 20, top: 16, bottom: 4, containLabel: true },
          tooltip: tooltip({ trigger: "axis", formatter: (ps) => `Minggu ${ps[0].axisValue}<br><b>${gbp(ps[0].value)}</b>` }),
          xAxis: Object.assign({}, axisCommon, { type: "category", data: w.labels.map(fmtDate), boundaryGap: false, splitLine: { show: false } }),
          yAxis: Object.assign({}, axisCommon, { type: "value", min: 100000, axisLabel: Object.assign({}, axisCommon.axisLabel, { formatter: gbpAxis }) }),
          series: [{ name: "Aktual", type: "line", data: w.revenue, symbol: "circle", symbolSize: 8, lineStyle: { width: 2, color: C.blue },
            itemStyle: { color: C.blue, borderColor: C.surface, borderWidth: 2 },
            markPoint: { symbol: "circle", symbolSize: 10, itemStyle: { color: C.blue, borderColor: "#fff", borderWidth: 2 },
              label: { show: true, position: "left", distance: 10, formatter: `Puncak aktual ${gbp(w.revenue[peak])}`, color: C.ink, fontWeight: 700, fontFamily: FONT,
                backgroundColor: "#fff", borderColor: C.blue, borderWidth: 1.5, borderRadius: 8, padding: [5, 8] },
              data: [{ coord: [peak, w.revenue[peak]] }] } }],
        }),
        table: { head: ["Minggu mulai", "Revenue net aktual"], right: [1], rows: w.labels.map((l, i) => [fmtDate(l) + " 2011", gbp(w.revenue[i])]) },
      };
    },
    forecast() {
      const f = D.forecast13;
      return {
        option: base({
          grid: { left: 4, right: 4, top: 22, bottom: 4, containLabel: true },
          tooltip: tooltip({ trigger: "item", formatter: (p) => `Minggu ${p.name}${p.dataIndex === 2 || p.dataIndex === 3 ? " (toko tutup Natal)" : ""}<br><b>£${p.value} rb</b>` }),
          xAxis: Object.assign({}, axisCommon, { type: "category", data: f.labels, splitLine: { show: false }, axisLabel: Object.assign({}, axisCommon.axisLabel, { interval: 1 }) }),
          yAxis: Object.assign({}, axisCommon, { type: "value", show: false }),
          series: [{ type: "bar", barMaxWidth: 24, data: f.values.map((v, i) => ({ value: v, itemStyle: { color: i === 2 || i === 3 ? C.blueSoft : C.blue, borderRadius: vbar() } })),
            label: { show: true, position: "top", color: C.ink, fontFamily: FONT, fontWeight: 700, fontSize: 11 } }],
        }),
        table: { head: ["Minggu mulai", "Ramalan revenue"], right: [1], rows: f.labels.map((l, i) => [l, `£${f.values[i]} rb`]).concat([["<b>Total</b>", "<b>£1,77 jt</b>"]]) },
      };
    },
    skuwape() {
      const s = D.skuWape;
      return { option: hbar({ names: s.map((x) => x.model), values: s.map((x) => x.value), colors: s.map((_, i) => i === 0 ? C.blue : C.grey),
                              label: (i) => nf(s[i].value, 1) + "%", nameWidth: 120, max: 380 }),
               table: { head: ["Model", "WAPE 13 minggu per SKU"], right: [1], rows: s.map((x) => [x.model, nf(x.value, 1) + "%"]) } };
    },
    auc() {
      const a = D.auc;
      return { option: hbar({ names: a.map((x) => x.model), values: a.map((x) => x.value), colors: a.map((_, i) => i === 0 ? C.blue : C.grey),
                              label: (i) => nf(a[i].value, 3), nameWidth: 170, max: 1 }),
               table: { head: ["Model", "AUC ROC"], right: [1], rows: a.map((x) => [x.model, nf(x.value, 3)]) } };
    },
    lift() {
      const l = D.lift;
      return {
        option: base({
          grid: { left: 4, right: 30, top: 22, bottom: 4, containLabel: true },
          tooltip: tooltip({ trigger: "item", formatter: (p) => `Desil ${p.name}<br><b>${nf(p.value, 1)}×</b> rata-rata` }),
          xAxis: Object.assign({}, axisCommon, { type: "category", data: l.labels, splitLine: { show: false } }),
          yAxis: Object.assign({}, axisCommon, { type: "value", max: 2.4, show: false }),
          series: [{ type: "bar", barMaxWidth: 24, data: l.values.map((v) => ({ value: v, itemStyle: { color: v > 1 ? C.blue : C.grey, borderRadius: vbar() } })),
            label: { show: true, position: "top", color: C.ink, fontFamily: FONT, fontWeight: 700, fontSize: 11, formatter: (p) => nf(p.value, 1) + "×" },
            markLine: refLine("y", 1, "acak (1,0×)") }],
        }),
        table: { head: ["Desil", "Lift"], right: [1], rows: l.labels.map((x, i) => [x, nf(l.values[i], 1) + "×"]) },
      };
    },
    markets() {
      const m = D.markets, near = new Set(["Netherlands", "Ireland", "Belgium"]);
      return { option: hbar({ names: m.map((x) => x.name), values: m.map((x) => x.value), colors: m.map((x) => near.has(x.name) ? C.blue : C.grey),
                              label: (i) => m[i].label, nameWidth: 120, max: 42 }),
               table: { head: ["Negara", "Potensi per tahun"], right: [1], rows: m.map((x) => [x.name, x.label]) } };
    },
  };

  // ---------- chart cards: header, source chip, table toggle ----------
  const instances = {};
  function buildCard(card) {
    const key = card.dataset.chart, after = Array.from(card.querySelectorAll("[data-after]"));
    after.forEach((n) => n.remove());
    const src = card.dataset.src === "data"
      ? '<span class="src data" title="Dihitung ulang dari online_retail_II.xlsx">Dihitung ulang · data UCI</span>'
      : `<span class="src deck">Deck · slide ${card.dataset.slide || ""}</span>`;
    card.insertAdjacentHTML("afterbegin",
      `<div class="card-top"><div><div class="ctitle">${esc(card.dataset.title || "")}</div>${card.dataset.sub ? `<div class="csub">${esc(card.dataset.sub)}</div>` : ""}</div>
       <div class="tools">${src}<button class="tbtn" type="button" aria-pressed="false">Tabel</button></div></div>
       <div class="chart" role="img" aria-label="${esc(card.dataset.title || key)}" style="height:${card.dataset.h || 300}px"></div><div class="tableview"></div>`);
    after.forEach((n) => card.appendChild(n));
    const btn = card.querySelector(".tbtn");
    btn.addEventListener("click", () => {
      const on = card.classList.toggle("show-table");
      btn.setAttribute("aria-pressed", String(on));
      btn.textContent = on ? "Grafik" : "Tabel";
      if (!on && instances[key]) instances[key].resize();
    });
  }
  function initChart(card) {
    const key = card.dataset.chart;
    if (instances[key]) return;
    const spec = CHARTS[key]();
    const el = card.querySelector(".chart");
    const chart = echarts.init(el, null, { renderer: "svg" });
    chart.setOption(spec.option);
    instances[key] = chart;
    card.querySelector(".tableview").innerHTML = table(spec.table.head, spec.table.rows, { right: spec.table.right });
  }
  document.querySelectorAll(".card[data-chart]").forEach(buildCard);

  // ---------- static content from DECK ----------
  html("team", D.team.slice(0, 2).join(" · ") + "<br>" + D.team.slice(2).join(" · "));
  html("ladder-mini", D.ladder.map((l) => `<div class="step"><div class="lv">${l.level}</div><div class="q">${l.q}</div><div class="v">${l.value}</div><div class="vt">${l.valueText}</div></div>`).join(""));
  html("kpi-table", table(["Metrik", "Tahun-1", "Tahun-2", "Δ"], D.kpi.map((k) => [`<b>${k.metric}</b>`, k.y1, `<b>${k.y2}</b>`, `<span class="chip ${k.good ? "pos" : "neg"}">${k.delta}</span>`]), { right: [1, 2, 3] }));
  html("findings", D.findings.map((f) => `<div class="tile finding"><img src="assets/icons/${f.icon}" alt=""><div><div class="v ${f.accent ? "blue" : ""}">${f.value}</div><div class="tx">${f.text}</div></div></div>`).join(""));
  html("sources", D.sources.map((s) => `<div class="src-item"><span class="nm">${s.name}</span><span class="ds">${s.desc}</span><span class="us">${s.use}</span></div>`).join(""));
  html("top10fix", table(["#", "Cara lama · per Description", "Revenue", "Versi bersih · per StockCode", "Revenue net"],
    D.top10Correction.map((r, i) => [String(i + 1).padStart(2, "0"), r.wrong ? `<span style="color:${C.neg}">${r.before}</span>` : r.before, r.beforeVal, r.after, `<b>${r.afterVal}</b>`]), { right: [2, 4] }));
  html("ladder", D.ladder.map((l) => `<div class="lvl"><div class="lname">${l.level}</div><div class="lq">${l.q}</div><ul>${l.methods.map((m) => `<li>${m}</li>`).join("")}</ul>
    <div class="lv">${l.value}</div><div class="csub">${l.valueText}</div><div class="tools-row">${l.tools.map((t) => `<span>${t}</span>`).join("")}</div></div>`).join(""));
  html("pipeline", D.pipeline.map((p) => `<div><b>${p[0]}</b><span>${p[1]}</span></div>`).join(""));
  html("stack", D.stack.map((s) => `<span>${s}</span>`).join(""));
  html("abc", D.abc.map((a) => `<div class="c4 tile"><div class="v blue">${a.value}</div><div class="tx">${a.text}</div></div>`).join(""));
  html("season-tiles", D.seasonTiles.map((a) => `<div class="c6 tile"><div class="v blue">${a.value}</div><div class="tx">${a.text}</div></div>`).join(""));
  html("order-tiles", D.orderTiles.map((a) => `<div class="c4 tile"><div class="v">${a.value}</div><div class="tx">${a.text}</div></div>`).join(""));
  html("bridge-kpi", D.bridgeKpi.map((k) => `<div class="kpi ${k.focus ? "focus" : ""}"><div class="lb">${k.label}</div><div class="v">${k.value}</div><div class="sb">${k.sub}</div></div>`).join(""));
  html("composition", D.composition.map((c, i) => `<div class="${i ? "b2" : ""}" style="flex:${c.count};background:${i ? "" : C.blue}">${nf(c.count)} ${c.label} (${c.pct}%)</div>`).join(""));
  html("segment-table", table(["Segmen", "Pelanggan", "Recency", "Frek.", "Nilai median", "P(beli 90 hr)", "Aksi utama"],
    D.segments.map((s) => [s.name, s.customers, s.recency, s.freq, s.median, `<b>${s.p90}</b>`, s.action]), { right: [1, 2, 3, 4, 5], hl: [2] }));
  html("concentration", D.concentration.map((a) => `<div class="tile"><div class="v blue">${a.value}</div><div class="tx">${a.text}</div></div>`).join(""));
  html("fx", esc(D.fx.detail));
  html("model-table", table(["Model", "WAPE", "Bias total", "Catatan"], D.backtestModels.map((m) => [m.best ? `<b style="color:${C.blue}">${m.model}</b>` : m.model, `<b>${m.wape}</b>`, m.bias, m.note]), { right: [1, 2] }));
  html("sku-note", esc(D.skuNote));
  const clvMax = D.clv.reduce((a, c) => a + c.totalNum, 0);
  html("clv-bar", D.clv.map((c, i) => `<div style="flex:${c.totalNum};background:${[C.blue, C.blueSoft, "#c4d4f6", C.grey][i]};color:${i ? C.ink : "#fff"}" title="${c.segment}: ${c.total}">${c.totalNum / clvMax > 0.12 ? c.total : ""}</div>`).join(""));
  html("clv-table", table(["Segmen", "Pelanggan", "P(beli 90 hr)", "CLV total", "CLV median"], D.clv.map((c) => [c.segment, c.customers, c.p90, `<b>${c.total}</b>`, c.perCust]), { right: [1, 2, 3, 4] }));
  html("clv-note", esc(D.clvNote));
  html("policy-table", table(["Kebijakan", "Biaya validasi", "Biaya test", "Fill rate", "SKU habis", "Nilai stok", "Status"],
    D.policies.map((p) => [p.policy, p.costVal, p.costTest, p.fill, p.stockout, p.stock, p.status]), { right: [1, 2, 3, 4, 5], hl: [D.policies.findIndex((p) => p.best)] }));
  html("outcomes", D.policyOutcomes.map((o, i) => `<div class="action ${i < 2 ? "focus" : ""}"><div class="nm" style="color:${i < 2 ? C.blue : C.ink}">${o.title}</div><div class="sp">${o.text}</div></div>`).join(""));
  html("stock-plan", table(["Produk", "Unit", "Nilai"], D.stockPlan.items.map((s) => [s.name, s.units, `<b>${s.value}</b>`]), { right: [1, 2] }) +
    `<div style="display:flex;align-items:baseline;gap:14px;margin-top:10px"><span class="big" style="font-size:40px">${D.stockPlan.total}</span><span class="note">${D.stockPlan.note}</span></div>`);
  html("actions", D.campaign.actions.map((a, i) => `<div class="action ${i === 0 ? "focus" : ""}"><div class="nm">${a.name}</div><div class="sp">${a.spend} · ${a.gain}</div>
    <div class="ct">${a.count}</div><div class="sp">${a.desc}</div><div class="sp" style="margin-top:8px;font-weight:700">PORSI BUDGET ${a.share}%</div><div class="meter"><i style="width:${a.share}%"></i></div></div>`).join(""));
  html("formula", D.campaign.formula.map((f, i, arr) => `<div class="f ${i === arr.length - 1 ? "res" : ""}"><b>${f[0]}</b><span>${f[1]}</span></div>` +
    (i < arr.length - 1 ? `<span class="op">${["×", "×", "×", "−", "="][i]}</span>` : "")).join(""));
  html("lessons", D.campaign.lessons.map((l, i) => `<div class="tile"><div class="decision" style="border:0;padding:0"><div class="num">${i + 1}</div><h3>${l.title}</h3><p>${l.text}</p></div></div>`).join(""));
  html("markets-new", `<div class="ctitle" style="margin-top:10px">Pasar baru (pelanggan potensial)</div>` +
    table(["Negara", "Pelanggan", "Potensi"], D.marketsNew.map((m) => [m.name, m.cust, m.value]), { right: [1, 2] }) + '<p class="note">Pakai untuk memilih negara uji coba, bukan target pasti.</p>');
  html("bundles", table(["Aturan", "Confidence", "Lift", "Nilai/thn"], D.bundles.map((b) => [b.rule, b.conf, b.lift, `<b>${b.value}</b>`]), { right: [1, 2, 3] }));
  html("bundle-note", esc(D.bundleNote));
  html("calendar", D.seasonIndex.labels.map((m, i) => `<div class="${i >= 8 && i <= 10 ? "peak" : i === 7 ? "pre" : ""}"><b>${m}</b>${nf(D.seasonIndex.values[i], 2)}×</div>`).join(""));
  html("cal-actions", D.calendarActions.map((c) => `<div class="src-item"><span class="nm">${c.when}</span><span class="ds">${c.what}</span></div>`).join(""));
  html("decisions", D.decisions.map((d, i) => `<div class="decision"><div class="num">${i + 1}</div><h3>${d.title}</h3><p>${d.text}</p></div>`).join(""));

  // ---------- cross-check table (deck vs recomputed) ----------
  const ok = R.checks.filter((c) => c.status === "sama").length;
  html("match-count", `${ok} dari ${R.checks.length}`);
  html("check-table", table(["Metrik", "Deck", "Dihitung ulang", "Status", "Catatan"],
    R.checks.map((c) => [esc(c.metric), esc(c.deck), `<b>${esc(c.recomputed)}</b>`, `<span class="status ${c.status === "sama" ? "ok" : "diff"}">${c.status === "sama" ? "sama" : "selisih"}</span>`, esc(c.note || "")]),
    { right: [1, 2] }));

  // ---------- newsvendor simulator (s* = Cu / (Cu + Co), deck slide 12) ----------
  const cu = $("cu"), co = $("co");
  function sim() {
    const u = parseFloat(cu.value), o = parseFloat(co.value), s = u / (u + o);
    $("sstar").textContent = nf(s * 100) + "%";
    $("cu-out").textContent = nf(u, 3).replace(/0+$/, "").replace(/,$/, ",0");
    $("co-out").textContent = nf(o, 3).replace(/0+$/, "").replace(/,$/, ",0");
    $("sim-text").textContent = `Kehabisan stok ${nf(u / o, 1)}× lebih mahal dari kelebihan stok, jadi stok ditambah sampai peluang cukupnya ${nf(s * 100)}%.`;
  }
  cu.addEventListener("input", sim); co.addEventListener("input", sim);
  $("sim-reset").addEventListener("click", () => { cu.value = D.newsvendor.cu; co.value = D.newsvendor.co; sim(); });
  sim();

  // ---------- tabs ----------
  const tabs = Array.from(document.querySelectorAll(".nav [data-view]"));
  function show(view) {
    if (!tabs.some((t) => t.dataset.view === view)) view = "masalah";
    tabs.forEach((t, i) => {
      const on = t.dataset.view === view;
      t.setAttribute("aria-selected", String(on)); t.tabIndex = on ? 0 : -1;
      if (on) $("pageno").textContent = String(i + 1).padStart(2, "0");
    });
    document.querySelectorAll("section.view").forEach((s) => s.classList.toggle("active", s.id === "view-" + view));
    const sec = $("view-" + view);
    sec.querySelectorAll(".card[data-chart]").forEach(initChart);
    sec.querySelectorAll(".card[data-chart]").forEach((c) => instances[c.dataset.chart] && instances[c.dataset.chart].resize());
  }
  tabs.forEach((t, i) => {
    t.addEventListener("click", () => { history.replaceState(null, "", "#" + t.dataset.view); show(t.dataset.view); });
    t.addEventListener("keydown", (e) => {
      const d = e.key === "ArrowRight" ? 1 : e.key === "ArrowLeft" ? -1 : 0;
      if (!d) return;
      const n = tabs[(i + d + tabs.length) % tabs.length]; n.focus(); n.click();
    });
  });
  window.addEventListener("hashchange", () => show(location.hash.slice(1)));
  window.addEventListener("resize", () => Object.values(instances).forEach((c) => c.resize()));
  show(location.hash.slice(1) || "masalah");
})();
