---
version: 1
slug: "streamlit-app-py"
primary_target: "streamlit_app.py"
related_targets: ["dashboard/sections.py"]
---

## Scope and mode

The Streamlit app (`streamlit_app.py`, `dashboard/`): all five pages. Visitor mode: Operate.

## Audience, task, constraints

Kelompok 3 presenting, and the lecturer or classmates checking numbers in Q&A. Task: pick a period and country, read the KPIs and their change from last year, find where, when and what drove revenue, and look up any number in a sortable table. Constraints: Indonesian UI; every number from the deck or recomputed from the UCI file; model results from the deck are labelled as unaffected by filters; journal content excluded; the HTML `site/` is out of scope.

## Chosen direction

Category standard, pinned by the brief ("more like common dashboard view, not the same as the deck"). Quality bar: Google Looker Studio and Metabase.

## Direction contract

THESIS: A working BI dashboard for one dataset: sidebar pages and filters, KPI row, chart grid, sortable tables. It refuses the slide arrangement it replaces: big headlines, takeaway bars, prose cards.

OWN-WORLD: Cool light-grey canvas with white panels, hairline borders and small corners; a deep ink-blue sidebar carrying navigation and filters; brand blue #1E5BD8 for the selected year and primary series; neutral grey for the previous year; green and red only for changes; Manrope with tabular figures for numbers.

STORY: The visitor sets Periode and Negara, reads five KPIs with their change against Tahun-1, scans charts for when, where and what, sorts a table to find a number, and can always tell recomputed data from deck model results.

FIRST VIEWPORT: Sidebar left: app name, five page links, Periode and Negara filters, source note. Main: page title with the active filters on one line; a row of five KPI cards (net revenue, order, pelanggan aktif, nilai per order, cancellation), each with its change and a monthly sparkline; below, a 2:1 grid of monthly net revenue (selected year over the previous-year ghost) and revenue by country; then the sortable country table.

FORM: Category standard (canon), pinned by the brief; references Looker Studio and Metabase. Signature move: the previous-year ghost; every time-based chart draws Tahun-1 as a pale grey trace behind Tahun-2, and every KPI states its change against it. The roll ran after the brief pinned the direction; the pinned category standard stands. seed:08dab1c36012935a

FINISH: unreviewed and undocumented is unfinished; this build ends with the finish review, the verdict, DESIGN.md, and every shipping raster carrying its provenance

## Unresolved

None.
