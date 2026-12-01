# Product

<!-- impeccable:product-schema 1 -->

## Platform

web

## Users

Kelompok 3 (Dika Aprilio Wibowo, Yulian Adiprana, Hesa Raya Untara, Andi Afgan Anshar), students in Teknologi Big Data at TRPL, Sekolah Vokasi IPB, 2026. They present their analysis of the Online Retail II dataset to the lecturer and the class on a desktop screen or projector. The lecturer and classmates may open the dashboard themselves to check a number during Q&A.

## Product Purpose

A dashboard of the group's analysis of UCI Online Retail II (1.067.371 transactions from a UK online giftware wholesaler, Dec 2009 – Dec 2011), from descriptive to prescriptive analytics. Success means any number asked about in the presentation can be found in seconds and traced to where it came from.

## Positioning

Every number is traceable: either printed in the group's pitch deck or recomputed from the raw UCI file, and a cross-check page shows where the two agree and where they differ (39 of 44 deck numbers reproduce exactly).

## Operating Context

- Used live during a class presentation and the Q&A that follows; the interface language is Indonesian.
- Periods follow the deck: Tahun-1 = Des 2009 – Nov 2010, Tahun-2 = Des 2010 – Nov 2011 (12 full months each).
- Filters: Periode (Tahun-1, Tahun-2, Keduanya) and Negara (Semua negara, Inggris, Luar Inggris, or one of the ten largest other countries).

## Capabilities and Constraints

- Two versions of the dashboard: the Streamlit app (Streamlit + Plotly, `streamlit_app.py` and `dashboard/`) and the static HTML version in `site/`. The HTML version keeps the deck's look by request; only the Streamlit app follows the common-dashboard layout.
- Data files: `site/data/deck.json` (numbers printed in the deck, slide per block), `site/data/recomputed.js` and `dashboard/explore.json` (recomputed from the UCI file by `scripts/build_data.py`).
- Model results (revenue forecast, SKU demand, churn, CLV, newsvendor stock policy, retention campaign, FP-Growth bundles, gravity model) come from the deck, are not retrained, and do not change with the filters.
- The group's journal draft is about a different dataset (FreshRetailNet-50K) and is out of scope.
- Runs on the Evergarden OCI server; code in the private repo `al-dioooo/kelompok3-dashboard`, trunk-based with pull requests.

## Brand Commitments

- Name: csv.analytics (Kelompok 3 · CSV), Teknologi Big Data 2026.
- The Streamlit dashboard must read as a common dashboard, not as a copy of the pitch deck's slides (request of 2026-12-01). Reference products for the quality bar: Google Looker Studio and Metabase dashboards.

## Evidence on Hand

- The pitch deck's printed numbers, in `site/data/deck.json`.
- The UCI file `online_retail_II.xlsx` (not committed; download steps in README.md) and everything recomputed from it.
- Absent, never to be invented: the group's notebook (.ipynb), real prices or costs beyond the deck's stated assumptions, and any user research.

## Product Principles

1. Traceable or absent: a number without a source does not appear.
2. Filters change only what the data can recompute; model results say so where they appear.
3. Answer "what is the number" in seconds, on a projector as well as a laptop.
4. Familiar beats novel: the layout of common BI dashboards, so nobody has to learn the tool during a presentation.
