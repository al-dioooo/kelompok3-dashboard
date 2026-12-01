"""csv.analytics: Online Retail II dashboard for Kelompok 3 (Streamlit version).

Run from the project root:  streamlit run streamlit_app.py
Pages live in views/. Numbers come from site/data/deck.json (printed in the pitch deck),
site/data/recomputed.js and dashboard/explore.json (recomputed from the UCI file).
"""
import streamlit as st

from dashboard.context import sidebar_filters
from dashboard.ui import inject_css

st.set_page_config(page_title="csv.analytics · Online Retail II", page_icon=":material/bar_chart:", layout="wide",
                   initial_sidebar_state="auto")
inject_css()

pages = [
    st.Page("views/ringkasan.py", title="Ringkasan", icon=":material/dashboard:", default=True),
    st.Page("views/produk.py", title="Produk & Musim", icon=":material/inventory_2:"),
    st.Page("views/pelanggan.py", title="Pelanggan", icon=":material/group:"),
    st.Page("views/prediksi.py", title="Prediksi & Rekomendasi", icon=":material/insights:"),
    st.Page("views/cek.py", title="Cek data", icon=":material/fact_check:"),
]

nav = st.navigation(pages, position="sidebar")
with st.sidebar:
    sidebar_filters()
    st.divider()
    st.html('<p class="srcnote">Data: UCI Online Retail II, 1.067.371 baris (Des 2009 – Des 2011), dihitung ulang dengan pandas. '
            'Hasil model dari pitch deck Kelompok 3, Teknologi Big Data 2026.</p>')

nav.run()
