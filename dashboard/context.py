"""The sidebar filters (Periode, Negara) and the data slice they select."""
from dataclasses import dataclass

import streamlit as st

from .data import load_explore

PERIODS = ["Tahun-1", "Tahun-2", "Keduanya"]
PERIOD_RANGE = {"Tahun-1": "Des 2009 – Nov 2010", "Tahun-2": "Des 2010 – Nov 2011", "Keduanya": "Des 2009 – Nov 2011"}
DISPLAY = {"EIRE": "Ireland (EIRE)"}  # the dataset's own country name for Ireland


def country_label(name: str) -> str:
    return DISPLAY.get(name, name)


@dataclass
class Selection:
    period: str
    group: str
    cell: dict          # data for the selected Periode × Negara
    prev: dict | None   # the same Negara in Tahun-1, when Tahun-2 is selected (the previous-year ghost)
    explore: dict

    @property
    def summary(self) -> str:
        base = f"{self.period} ({PERIOD_RANGE[self.period]}) · {country_label(self.group)}"
        if self.prev:
            return base + " · dibanding Tahun-1"
        if self.period == "Tahun-1":
            return base + " · tidak ada tahun sebelumnya di data"
        return base


def sidebar_filters() -> None:
    explore = load_explore()
    st.sidebar.segmented_control("Periode", PERIODS, default="Tahun-2", required=True, key="periode", width="stretch",
                                 help="Tahun-1 = Des 2009 – Nov 2010, Tahun-2 = Des 2010 – Nov 2011 (sama dengan deck).")
    st.sidebar.selectbox("Negara", explore["groups"], key="negara", format_func=country_label,
                         help="Sepuluh negara terbesar setelah Inggris, menurut net revenue Des 2009 – Nov 2011.")


def selection() -> Selection:
    explore = load_explore()
    period = st.session_state.get("periode") or "Tahun-2"
    group = st.session_state.get("negara", "Semua negara")
    prev = explore["cells"]["Tahun-1"][group] if period == "Tahun-2" else None
    return Selection(period, group, explore["cells"][period][group], prev, explore)
