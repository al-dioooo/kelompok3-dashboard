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


def month_label(period: str, with_year: bool = False, full_year: bool = False) -> str:
    """'2010-12' -> 'Des', 'Des 10' or 'Des 2010'."""
    year, month = period.split("-")
    suffix = f" {year}" if full_year else f" {year[2:]}" if with_year else ""
    return MONTHS_ID[int(month) - 1] + suffix


def vs_prev(delta: str | None) -> str | None:
    """Label a KPI change with what it is compared against."""
    return f"{delta} vs Tahun-1" if delta else None


def parse_gbp(text: str) -> float:
    """Deck money text to pounds: '£206,7 rb', '£1,76 jt', '£14.160', '+£64,2 rb', '−£548 rb'."""
    t = text.strip()
    sign = -1 if t[0] in "−-" else 1
    t = t.lstrip("+−-").lstrip("£")
    number, _, unit = t.partition(" ")
    value = float(number.replace(".", "").replace(",", "."))
    return sign * value * {"jt": 1e6, "rb": 1e3}.get(unit, 1)


def parse_pct(text: str) -> float | None:
    """Deck percent text to a fraction: '77,2%', '+3,9%', '−4,3%'; '—' gives None."""
    t = text.strip()
    if not t or t[0] in "—–":
        return None
    sign = -1 if t[0] in "−-" else 1
    return sign * float(t.lstrip("+−-").rstrip("%").replace(",", ".")) / 100


def gbp_short(value: float, signed_: bool = False) -> str:
    """£ amount as the deck prints it: £5,88 jt, £531 rb, £2,6 rb, £952 (with + or − when signed_)."""
    sign = ("+" if value >= 0 else "−") if signed_ else ("−" if value < 0 else "")
    v = abs(value)
    if v >= 1e6:
        body = f"{nf(v / 1e6, 2)} jt"
    elif v >= 1e3:
        thousands = v / 1e3
        body = f"{nf(thousands, 0 if abs(thousands - round(thousands)) < 0.05 else 1)} rb"
    else:
        body = nf(v)
    return f"{sign}£{body}"


def pct_signed(value: float | None) -> str:
    if value is None:
        return "–"
    return ("+" if value >= 0 else "−") + nf(abs(value) * 100, 1) + "%"


def gbp_tick(value: float) -> str:
    """Axis tick: £0, £400 rb, £1,2 jt."""
    if value == 0:
        return "£0"
    if abs(value) >= 1e6:
        return f"£{nf(value / 1e6, 1)} jt"
    return f"£{nf(value / 1e3)} rb"
