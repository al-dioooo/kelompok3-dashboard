"""Indonesian number formatting: 1.067.371 and 9,16."""

_SWAP = str.maketrans({",": ".", ".": ","})
MONTHS_ID = ["Jan", "Feb", "Mar", "Apr", "Mei", "Jun", "Jul", "Agu", "Sep", "Okt", "Nov", "Des"]
WEEKDAYS_ID = ["Sen", "Sel", "Rab", "Kam", "Jum", "Sab", "Min"]


def nf(value: float, digits: int = 0) -> str:
    return f"{value:,.{digits}f}".translate(_SWAP)


def gbp(value: float) -> str:
    size = abs(value)
    if size >= 1e6:
        return f"£{nf(value / 1e6, 2)} jt"
    if size >= 1e3:
        return f"£{nf(value / 1e3, 1)} rb"
    return f"£{nf(value)}"


def signed(value: float, digits: int = 2) -> str:
    return ("+" if value > 0 else "−") + nf(abs(value), digits)


def change_pct(now: float, before: float) -> str:
    """Delta text for st.metric. ASCII minus so Streamlit colours a fall red."""
    diff = (now / before - 1) * 100
    return ("+" if diff >= 0 else "-") + nf(abs(diff), 1) + "%"


def change_points(now: float, before: float) -> str:
    diff = (now - before) * 100
    return ("+" if diff >= 0 else "-") + nf(abs(diff), 1) + " poin"


def month_label(period: str, with_year: bool = False) -> str:
    """'2010-12' -> 'Des' or 'Des 10'."""
    year, month = period.split("-")
    return MONTHS_ID[int(month) - 1] + (f" {year[2:]}" if with_year else "")


def gbp_tick(value: float) -> str:
    """Axis tick: £0, £400 rb, £1,2 jt."""
    if value == 0:
        return "£0"
    if abs(value) >= 1e6:
        return f"£{nf(value / 1e6, 1)} jt"
    return f"£{nf(value / 1e3)} rb"
