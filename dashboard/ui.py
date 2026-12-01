"""Deck-style building blocks. Reuses site/assets/style.css so both dashboards look the same."""
import base64
import html
from functools import lru_cache

import pandas as pd
import streamlit as st

from .data import ROOT

ASSETS = ROOT / "site" / "assets"
C = {"blue": "#1e5bd8", "blue_soft": "#8fb0ee", "grey": "#8a909b", "ink": "#16181d", "muted": "#5c6066",
     "line": "#d9dce2", "grid": "#eceef2", "neg": "#b42318"}

# Streamlit-specific layout on top of the shared stylesheet.
OVERRIDES = """
html, body, .stApp, .stApp button, .stApp input, .stApp p, .stApp label { font-family: Manrope, system-ui, sans-serif; }
.block-container { max-width: 1440px; padding-top: 1.5rem; }
header[data-testid="stHeader"] { background: transparent; }
.hero { border-radius: 24px; margin-bottom: 8px; }
.hero .wrap { padding: 32px 36px; }
.stTabs [role="tablist"] { gap: 10px; border-bottom: 1px solid var(--line); }
.stTabs [data-testid="stTab"], .stTabs [data-testid="stTab"] p { font-size: 16px; color: var(--muted); }
.stTabs [data-testid="stTab"][aria-selected="true"], .stTabs [data-testid="stTab"][aria-selected="true"] p { color: var(--blue); font-weight: 700; }
h2.headline { margin-top: 8px; }
.shead { margin-top: 18px; }
.card-head { display: flex; flex-wrap: wrap; justify-content: space-between; gap: 6px 12px; }
.card-head > div:first-child { flex: 1 1 240px; }
.stExpander summary p { font-size: 13px; font-weight: 600; color: var(--muted); }
.chip, th { white-space: nowrap; }
div[data-testid="stMetricValue"] { font-size: 84px; font-weight: 700; color: var(--blue); letter-spacing: -2px; line-height: 1; }
div[data-testid="stMetricLabel"] p { color: var(--blue); font-weight: 600; letter-spacing: .9px; text-transform: uppercase; font-size: 13px; }
"""


@lru_cache
def data_uri(rel_path: str) -> str:
    """Embed a file from site/assets as a data URI (no copies, no static file server needed)."""
    path = ASSETS / rel_path
    mime = {".png": "image/png", ".svg": "image/svg+xml", ".woff2": "font/woff2"}[path.suffix]
    return f"data:{mime};base64," + base64.b64encode(path.read_bytes()).decode()


def inject_css() -> None:
    css = (ASSETS / "style.css").read_text(encoding="utf-8")
    css = css.replace('url("vendor/manrope-latin-wght-normal.woff2")', f'url("{data_uri("vendor/manrope-latin-wght-normal.woff2")}")')
    st.html(f"<style>{css}\n{OVERRIDES}</style>")


def esc(text) -> str:
    return html.escape(str(text))


def block_head(tag: str, badge: str, headline: str | None = None, context: str | None = None) -> None:
    """Slide header: tag pill, badge, headline (HTML allowed for the blue <em>), context line."""
    out = f'<div class="shead"><span class="tag">{tag}</span><span class="badge">{badge}</span></div>'
    if headline:
        out += f'<h2 class="headline">{headline}</h2>'
    if context:
        out += f'<p class="context">{context}</p>'
    st.html(out)


def phead(n: int, title: str) -> None:
    st.html(f'<div class="phead"><span class="n">{n}</span><span class="t">{title}</span></div>')


def takeaway(text: str) -> None:
    st.html(f'<div class="takeaway"><img src="{data_uri("icons/ikon-bulb.svg")}" alt=""><span>{text}</span></div>')


def source(text: str) -> None:
    st.html(f'<p class="source">{text}</p>')


def src_chip(src: str, slide: str | None = None) -> str:
    if src == "data":
        return '<span class="src data">Dihitung ulang · data UCI</span>'
    return f'<span class="src deck">Deck · slide {slide}</span>' if slide else '<span class="src deck">Deck</span>'


def table(head: list, rows: list, right=(), hl=()) -> str:
    th = "".join(f'<th class="{"r" if i in right else ""}">{esc(h)}</th>' for i, h in enumerate(head))
    body = "".join(
        f'<tr class="{"hl" if ri in hl else ""}">' + "".join(f'<td class="{"r" if i in right else ""}">{c}</td>' for i, c in enumerate(r)) + "</tr>"
        for ri, r in enumerate(rows))
    return f"<table><thead><tr>{th}</tr></thead><tbody>{body}</tbody></table>"


def card(title: str, body_html: str, src: str = "deck", slide: str | None = None, sub: str | None = None, focus: bool = False) -> None:
    """A static deck card (tables, lists) with the same header as chart cards."""
    st.html(f'<div class="card{" focus" if focus else ""}">{card_head(title, src, slide, sub)}{body_html}</div>')


def card_head(title: str, src: str, slide: str | None, sub: str | None) -> str:
    subline = f'<div class="csub">{esc(sub)}</div>' if sub else ""
    return (f'<div class="card-head"><div><div class="ctitle">{esc(title)}</div>{subline}</div>'
            f'<div class="tools">{src_chip(src, slide)}</div></div>')


def chart(title: str, fig, table_df: pd.DataFrame, src: str = "deck", slide: str | None = None,
          sub: str | None = None, key: str | None = None) -> None:
    """Chart card: header with source chip, the Plotly chart, and its table view in an expander."""
    with st.container(border=True):
        st.html(card_head(title, src, slide, sub))
        st.plotly_chart(fig, width="stretch", config={"displayModeBar": False}, key=key)
        with st.expander("Tabel"):
            st.dataframe(table_df, hide_index=True, width="stretch")


def tiles(items: list, cls: str = "c4", blue: bool = True) -> None:
    v = "v blue" if blue else "v"
    st.html('<div class="grid" style="gap:16px">' + "".join(
        f'<div class="{cls} tile"><div class="{v}">{esc(t["value"])}</div><div class="tx">{esc(t["text"])}</div></div>' for t in items) + "</div>")
