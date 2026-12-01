"""Dashboard building blocks: page header, KPI cards, panels with a source line, sortable tables."""
import base64
import html
from contextlib import contextmanager
from functools import lru_cache

import pandas as pd
import streamlit as st

from .data import ROOT

FONT_FILE = ROOT / "site" / "assets" / "vendor" / "manrope-latin-wght-normal.woff2"
C = {"blue": "#1e5bd8", "blue_soft": "#a9c0f2", "ghost": "#c9ced6", "grey": "#8a909b", "ink": "#16181d", "muted": "#5c6066",
     "line": "#dfe3ea", "grid": "#e9ecf1", "neg": "#b42318", "pos": "#127a5a", "ink_line": "#3a4150"}

CSS = """
@font-face { font-family: "Manrope"; src: url("%(font)s") format("woff2"); font-weight: 200 800; font-display: swap; }
.stApp, .stApp button, .stApp input, .stApp textarea, .stApp label, .stApp p, .stApp li { font-family: Manrope, system-ui, sans-serif; }
.block-container { max-width: 1480px; padding-top: 2.2rem; padding-bottom: 3rem; }
header[data-testid="stHeader"] { background: transparent; }
::selection { background: #cfdcf8; color: #16181d; }
.stApp, div[data-testid="stMetricValue"], [data-testid="stMetricDelta"], .ph p { font-variant-numeric: tabular-nums; }
* { scrollbar-width: thin; scrollbar-color: #b8c0cc transparent; }

/* page header */
.ph h1 { font-size: 1.75rem; font-weight: 700; letter-spacing: -0.02em; margin: 0; padding: 0; line-height: 1.2; color: #16181d; }
.ph p { margin: 6px 0 0; color: #5c6066; font-size: 0.95rem; }

/* panels and KPI cards are white on the grey canvas */
[class*="st-key-panel-"], [class*="st-key-kpi-"] { background: #ffffff; }
[class*="st-key-panel-"] { padding: 4px 2px 2px; }
.pt { display: flex; justify-content: space-between; align-items: baseline; gap: 12px; flex-wrap: wrap; }
.pt h3 { font-size: 1rem; font-weight: 700; margin: 0; padding: 0; color: #16181d; letter-spacing: -0.005em; }
.pt .src { font-size: 0.78rem; color: #5c6066; white-space: nowrap; }
.pt .src b { font-weight: 600; }
.pt .dot { display: inline-block; width: 7px; height: 7px; border-radius: 50%%; margin-right: 6px; vertical-align: 1px; }
.pd { margin: 2px 0 0; color: #5c6066; font-size: 0.85rem; }
div[data-testid="stMetricValue"] { font-weight: 700; letter-spacing: -0.01em; }
[class*="st-key-kpi-"] { padding: 0.75rem 0.8rem; }
[data-testid="stMetricDelta"] { font-size: 0.8rem; }
div[data-testid="stMetricLabel"] p { font-weight: 600; color: #5c6066; }

/* KPI cards in one row share a height */
[data-testid="stColumn"]:has([class*="st-key-kpi-"]) > [data-testid="stVerticalBlock"],
[data-testid="stLayoutWrapper"]:has(> [class*="st-key-kpi-"]), [class*="st-key-kpi-"] { height: 100%%; }
/* panels in one grid row end on one line */
[data-testid="stColumn"]:has([class*="st-key-panel-"]) > [data-testid="stVerticalBlock"],
[data-testid="stLayoutWrapper"]:has(> [class*="st-key-panel-"]), [data-testid="stColumn"] [class*="st-key-panel-"] { height: 100%%; }

/* sidebar: the app name sits above Streamlit's page navigation */
[data-testid="stSidebarNav"]::before { content: "csv.analytics"; display: block; color: #ffffff; font-weight: 700; font-size: 1.15rem;
  letter-spacing: -0.01em; padding: 0.2rem 1rem 0.85rem; }
section[data-testid="stSidebar"] [data-testid="stButtonGroup"] { flex-wrap: nowrap; }
section[data-testid="stSidebar"] [data-testid="stButtonGroup"] button { padding: 0.3rem 0.55rem; min-width: 0; flex: 1 1 0; }
section[data-testid="stSidebar"] [data-testid="stButtonGroup"] button p { font-size: 0.85rem; white-space: nowrap; }
section[data-testid="stSidebar"] .srcnote { color: #b9c6de; font-size: 0.78rem; line-height: 1.45; }
"""


@lru_cache
def _font_uri() -> str:
    return "data:font/woff2;base64," + base64.b64encode(FONT_FILE.read_bytes()).decode()


def inject_css() -> None:
    st.html("<style>" + CSS % {"font": _font_uri()} + "</style>")


def esc(text) -> str:
    return html.escape(str(text))


def page_header(title: str, subtitle: str) -> None:
    st.html(f'<div class="ph"><h1>{esc(title)}</h1><p>{esc(subtitle)}</p></div>')


def kpi(col, key: str, label: str, value: str, delta: str | None = None, trend=None, inverse: bool = False, help: str | None = None,
        chart_type: str = "line") -> None:
    """One KPI card: value, change against Tahun-1 (when there is one) and a monthly sparkline."""
    with col.container(border=True, key=f"kpi-{key}"):
        st.metric(label, value, delta=delta, delta_color="inverse" if inverse else "normal", help=help,
                  chart_data=[v if v is not None else 0 for v in trend] if trend else None, chart_type=chart_type)


@contextmanager
def panel(key: str, title: str, source: str, filtered: bool, note: str | None = None):
    """A white panel with its title and where its numbers come from (and whether the filters apply)."""
    color, scope = (C["blue"], "ikut filter") if filtered else (C["grey"], "tidak ikut filter")
    head = (f'<div class="pt"><h3>{esc(title)}</h3><span class="src"><span class="dot" style="background:{color}"></span>'
            f'<b>{esc(source)}</b> · {scope}</span></div>')
    if note:
        head += f'<p class="pd">{esc(note)}</p>'
    with st.container(border=True, key=f"panel-{key}"):
        st.html(head)
        yield


def chart(fig, key: str) -> None:
    st.plotly_chart(fig, width="stretch", config={"displayModeBar": False}, key=key)


def table(df: pd.DataFrame, formats: dict | None = None, height: int | None = None) -> None:
    """Sortable table. Formatting is display-only, so sorting still uses the numbers."""
    styler = df.style.format(formats or {}, na_rep="–").hide(axis="index")
    kwargs = {"height": height} if height else {}
    st.dataframe(styler, hide_index=True, width="stretch", **kwargs)


def model_note(text: str = "Hasil model dari pitch deck Kelompok 3. Filter Periode dan Negara tidak mengubah angka ini.") -> None:
    st.info(text, icon=":material/info:")
