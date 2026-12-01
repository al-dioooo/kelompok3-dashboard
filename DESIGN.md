---
name: csv.analytics
description: Online Retail II dashboard for Kelompok 3, Streamlit app in the common BI dashboard layout.
colors:
  brand-blue: "#1e5bd8"
  brand-blue-soft: "#a9c0f2"
  canvas: "#f4f6f9"
  panel: "#ffffff"
  ink: "#16181d"
  muted: "#5c6066"
  hairline: "#dfe3ea"
  grid: "#e9ecf1"
  ghost-line: "#8a909b"
  ghost-fill: "#c9ced6"
  sidebar-ink: "#13233f"
  sidebar-raised: "#1c3159"
  sidebar-border: "#34507f"
  sidebar-text: "#e8edf7"
  sidebar-note: "#b9c6de"
  sidebar-accent: "#8fb0ee"
  rise: "#127a5a"
  fall: "#b42318"
typography:
  display:
    fontFamily: "Manrope, system-ui, sans-serif"
    fontSize: "1.75rem"
    fontWeight: 700
    lineHeight: 1.2
    letterSpacing: "-0.02em"
  headline:
    fontFamily: "Manrope, system-ui, sans-serif"
    fontWeight: 700
    letterSpacing: "-0.01em"
    fontFeature: "tnum"
  title:
    fontFamily: "Manrope, system-ui, sans-serif"
    fontSize: "1rem"
    fontWeight: 700
    letterSpacing: "-0.005em"
  body:
    fontFamily: "Manrope, system-ui, sans-serif"
    fontSize: "0.95rem"
    fontWeight: 400
    fontFeature: "tnum"
  label:
    fontFamily: "Manrope, system-ui, sans-serif"
    fontSize: "0.78rem"
    fontWeight: 600
  chart:
    fontFamily: "Manrope, system-ui, sans-serif"
    fontSize: "12px"
    fontWeight: 400
rounded:
  base: "0.5rem"
  mark: "3px"
  dot: "50%"
spacing:
  page-top: "2.2rem"
  page-bottom: "3rem"
  header-gap: "6px"
  title-source-gap: "12px"
components:
  kpi-card:
    backgroundColor: "{colors.panel}"
    textColor: "{colors.ink}"
    rounded: "{rounded.base}"
    padding: "0.75rem 0.8rem"
  panel:
    backgroundColor: "{colors.panel}"
    textColor: "{colors.ink}"
    rounded: "{rounded.base}"
    padding: "4px 2px 2px"
  panel-title:
    textColor: "{colors.ink}"
    typography: "{typography.title}"
  source-line:
    textColor: "{colors.muted}"
    typography: "{typography.label}"
  source-dot-filtered:
    backgroundColor: "{colors.brand-blue}"
    rounded: "{rounded.dot}"
    size: "7px"
  source-dot-fixed:
    backgroundColor: "{colors.ghost-line}"
    rounded: "{rounded.dot}"
    size: "7px"
  sidebar:
    backgroundColor: "{colors.sidebar-ink}"
    textColor: "{colors.sidebar-text}"
  sidebar-segmented-option:
    backgroundColor: "{colors.sidebar-raised}"
    textColor: "{colors.sidebar-text}"
    rounded: "{rounded.base}"
    padding: "0.3rem 0.55rem"
  sidebar-segmented-option-selected:
    textColor: "{colors.sidebar-accent}"
  bar-mark:
    backgroundColor: "{colors.brand-blue}"
    rounded: "{rounded.mark}"
  bar-mark-context:
    backgroundColor: "{colors.brand-blue-soft}"
    rounded: "{rounded.mark}"
  bar-ghost:
    backgroundColor: "{colors.ghost-fill}"
    rounded: "{rounded.mark}"
---

# Design System: csv.analytics

Scope: the Streamlit app only (`streamlit_app.py`, `views/`, `dashboard/`, `.streamlit/config.toml`); the deck-styled HTML version in `site/` is a separate, intentionally unchanged look and is not governed by this file.

## Overview

**Creative North Star: "The Analyst's Workbench"**

A working BI dashboard for one dataset, in the register of Looker Studio and Metabase: a deep ink-blue sidebar holds the app name, page links and the two filters; the main area is a cool light-grey canvas on which white panels sit in a grid. Nothing on the page performs. The largest type is a 1.75rem page title; every other voice is a panel title, a number, or a small source line.

The system has one accent and one move. Brand blue marks the selected period and the series being read; everything else is ink, grey or hairline. The move is the previous-year ghost: wherever time is on an axis, Tahun-1 sits behind Tahun-2 as a pale grey trace, and every KPI states its change against it. Green and red exist only to say whether a number rose or fell.

Density is moderate and stable: KPI cards in one row share a height, panels in one grid row end on one line, and figures are tabular so columns of numbers align. Every panel says where its numbers come from and whether the filters touch them.

**Key Characteristics:**
- Ink-blue sidebar, grey canvas, white panels with hairline borders and 8px corners.
- One accent (brand blue) for the selected period; a lighter blue for context bars.
- Previous-year ghost behind every time-based chart; change vs Tahun-1 on every KPI.
- Manrope throughout, tabular figures, Indonesian number formatting (1.067.371; 9,16; £9,33 jt).
- Flat: depth comes from white-on-grey and hairlines, never from shadows.

## Colors

A cool, near-neutral palette carried by a single saturated blue, with green and red held back for direction of change.

### Primary
- **Kelompok Blue** (brand-blue): the selected period's line, markers and columns; the highlighted bars in ranked charts; the filtered-source dot; the Streamlit primary color (selected controls, focus).
- **Context Blue** (brand-blue-soft): bars that are in the chart for comparison but not in the current selection (countries outside the Negara filter, non-highlighted SKUs and features), and the "prediksi model" points in the dumbbell.

### Neutral
- **Cool Canvas** (canvas): the page background behind all panels.
- **Panel White** (panel): KPI cards, panels, hover labels.
- **Ink** (ink): page and panel titles, KPI values, chart labels at bar tips.
- **Muted Slate** (muted): subtitles, panel notes, source lines, KPI labels, axis ticks, legend text, reference lines.
- **Hairline** (hairline): panel and widget borders, x-axis line, hover-label border, dumbbell connectors.
- **Grid** (grid): horizontal gridlines only.
- **Ghost Line** (ghost-line): the previous-year line trace, and the dot for sources the filters do not change.
- **Ghost Fill** (ghost-fill): the previous-year column drawn wider behind each current column.

### Sidebar
- **Sidebar Ink** (sidebar-ink) background, **Sidebar Raised** (sidebar-raised) for inputs and segmented options, **Sidebar Border** (sidebar-border), **Sidebar Text** (sidebar-text), **Sidebar Accent** (sidebar-accent) for the selected control, **Sidebar Note** (sidebar-note) for the data-source note.

### Change
- **Rise Green** (rise) and **Fall Red** (fall): KPI deltas and their sparklines, and positive versus negative bars in diverging charts (customer bridge and flow).

### Named Rules
**The One Accent Rule.** Brand blue means "the selection you are reading". Comparison data steps down to context blue or ghost grey; no second hue is introduced for a series.

**The Signal-Only Rule.** Green and red appear only where a value rose or fell (KPI delta, diverging bars). They never decorate a category or a status.

## Typography

**Display Font:** Manrope (self-hosted variable woff2, weights 200 to 800, with system-ui fallback)
**Body Font:** Manrope
**Label/Mono Font:** Manrope, no separate mono

**Character:** One geometric-humanist sans for everything; hierarchy comes from weight (700 for titles and values, 600 for labels) and size, not from a second family.

### Hierarchy
- **Display** (700, 1.75rem, 1.2, -0.02em): the page title, once per page.
- **Headline** (700, Streamlit metric size, -0.01em, tabular): KPI values.
- **Title** (700, 1rem, -0.005em): panel titles.
- **Body** (400, 0.95rem): the page subtitle carrying the active filters on one line; panel notes at 0.85rem.
- **Label** (600, 0.78rem): source lines under panel titles (source name bold, scope regular) and KPI labels in muted slate; delta text at 0.8rem.
- **Chart** (400, 12px): axis ticks, legends and value labels; hover labels at 13px.

### Named Rules
**The Tabular Rule.** Every number on the page uses tabular figures, and every number is preformatted in Indonesian convention (period for thousands, comma for decimals, "rb" and "jt" for £ thousands and millions); charts set `separators=",."` so Plotly agrees.

## Layout

Wide layout, content capped at 1480px, 2.2rem above and 3rem below. Sidebar left (Streamlit page navigation plus filters); collapses to a toggle on mobile, where KPI cards and panels stack to one column.

Page anatomy, top to bottom: page header (title plus one-line filter summary); one row of four or five KPI cards (`gap="small"`); then panel rows on a 12-column feel using ratios 2:1, 3:2, 1:2, 1.4:1:1 or halves (`gap="medium"`); full-width sortable tables last.

**The Equal-Height Rule.** KPI cards in a row share one height, and panels in one grid row stretch to end on one line.

Charts sit flush in panels: transparent backgrounds, 4 to 12px margins, fixed axes (no zoom), no mode bar. Horizontal bar charts size by row (30px per bar).

## Elevation & Depth

Flat. No shadows anywhere. Depth is two tonal layers: white panels on the cool grey canvas, bounded by a hairline border. The sidebar is the only dark plane.

**The Flat Panel Rule.** A panel is white, hairlined and shadowless; separation comes from the canvas showing between panels.

## Shapes

Small, consistent corners: 8px on panels, cards and widgets (Streamlit `baseRadius`); 3px on every bar mark; full circles only for the 7px source dot and line markers (7px, white 1.5px ring). Lines are thin: 2.5px for the selected series, 1.5px for the ghost, 1px for reference and zero lines.

## Components

### KPI Card
Bordered white container: label (with help tooltip), value, delta "±x,x% vs Tahun-1" (or "poin" for rates), and a monthly sparkline that takes the delta's color. Cancellation uses inverse delta coloring (a rise is red). With Tahun-1 selected there is no delta, because the data has no earlier year.

### Panel
White bordered container. Header row: title left, source line right (wraps below on narrow panels): a 7px dot (blue = follows the filters, grey = does not), the source name in bold, then "ikut filter" or "tidak ikut filter". An optional muted note line below explains the chart's encoding. A "Lihat data" expander under a chart opens the numbers as a table.

### Charts
- **Line with ghost:** selected period blue 2.5px with white-ringed markers; Tahun-1 grey 1.5px line behind; unified x hover; legend top-left, not clickable.
- **Columns with ghost:** Tahun-1 as a wide ghost-fill column (0.8) with the current period as a narrow blue column (0.42) overlaid; optional 1px muted reference line with a label.
- **Ranked horizontal bars:** sorted, value label at the tip in ink, no x axis; blue for selected or highlighted, context blue for the rest; diverging variant draws a zero line and uses rise/fall.
- **Grouped columns, multi-line, Lorenz, dumbbell:** same base (hairline axis, grid-only y, muted ticks, ink labels).

### Inputs / Navigation
Sidebar carries the app name "csv.analytics" (700, 1.15rem, white) above Streamlit's page links with Material icons. Periode is a full-width segmented control whose three options share the width without wrapping (0.85rem labels); Negara is a select box. A divider and the data-source note close the sidebar.

### Table
Streamlit dataframe, full width, index hidden; display formatting only, so column sorting still uses the raw numbers; missing values show "–".

### Model Note
A Streamlit info callout with the Material info icon, stating that deck model results do not change with the filters.

### Previous-Year Ghost (signature)
Every time-based chart draws Tahun-1 behind Tahun-2 in grey when Tahun-2 is selected, and every KPI states its change against Tahun-1.

## Do's and Don'ts

### Do:
- **Do** draw Tahun-1 as the grey ghost behind the selected period on every time-based chart, and label every KPI change "vs Tahun-1".
- **Do** give every panel a source line with the blue or grey dot saying whether the filters apply.
- **Do** preformat every displayed number in Indonesian convention and keep tabular figures.
- **Do** keep panels white, hairlined, 8px-cornered and shadowless on the grey canvas, with rows equal in height.
- **Do** reserve brand blue for the selection and step comparison data down to context blue or grey.

### Don't:
- **Don't** use green or red for anything but rise and fall.
- **Don't** add shadows, gradients or a second accent hue to panels or series.
- **Don't** rebuild the deck's slide arrangement here: no headline larger than the 1.75rem page title, no takeaway bars, no prose cards.
- **Don't** borrow styling from `site/`; it is a separate deck-styled surface.
