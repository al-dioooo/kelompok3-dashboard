"""Streamlit version of the Kelompok 3 Online Retail II dashboard.

Run from the project root:  streamlit run streamlit_app.py
It reads the same data as the HTML version: site/data/deck.json and site/data/recomputed.js.
"""
import streamlit as st

from dashboard import sections
from dashboard.data import load_deck, load_recomputed
from dashboard.ui import inject_css

st.set_page_config(page_title="csv.analytics · Online Retail II · Kelompok 3", page_icon=":material/bar_chart:", layout="wide")

TABS = {
    "Masalah": sections.masalah,
    "Data": sections.data,
    "Descriptive": sections.descriptive,
    "Diagnostic": sections.diagnostic,
    "Predictive": sections.predictive,
    "Prescriptive": sections.prescriptive,
    "Dampak": sections.dampak,
    "Cek data": sections.cek,
}

deck, recomputed = load_deck(), load_recomputed()
inject_css()
sections.hero(deck)
for tab, render in zip(st.tabs(list(TABS)), TABS.values()):
    with tab:
        render(deck, recomputed)

st.html('<footer><div>Dashboard remake dari pitch deck Kelompok 3 (Dika Aprilio Wibowo, Yulian Adiprana, Hesa Raya Untara, Andi Afgan Anshar) · '
        'Teknologi Big Data, TRPL Sekolah Vokasi IPB 2026 · Data: UCI Online Retail II (CC BY 4.0) · Grafik: Plotly · Font: Manrope (OFL)</div></footer>')
