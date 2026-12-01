"""Indonesian number formatting: 1.067.371 and 9,16 (same rules as the HTML dashboard)."""

_SWAP = str.maketrans({",": ".", ".": ","})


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
