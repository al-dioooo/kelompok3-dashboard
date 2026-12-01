"""Plotly builders for the dashboard. Signature move: the previous-year ghost (Tahun-1 drawn
pale behind Tahun-2). Thin marks, hairline grid, labels in ink, values preformatted in Indonesian."""
import plotly.graph_objects as go

from .ui import C

FONT = "Manrope, system-ui, sans-serif"
ROW = 30  # px per bar in horizontal bar charts


def _base(fig: go.Figure, height: int, legend: bool = False) -> go.Figure:
    fig.update_layout(
        height=height, margin=dict(l=4, r=12, t=30 if legend else 8, b=4), bargap=0.4, separators=",.",
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family=FONT, color=C["ink"], size=12), showlegend=legend,
        legend=dict(orientation="h", x=0, y=1.0, xanchor="left", yanchor="bottom", font=dict(color=C["muted"], size=12), itemclick=False),
        hoverlabel=dict(bgcolor="#ffffff", bordercolor=C["line"], font=dict(family=FONT, color=C["ink"], size=13)),
    )
    fig.update_xaxes(showgrid=False, zeroline=False, linecolor=C["line"], tickfont=dict(color=C["muted"]), ticks="", fixedrange=True)
    fig.update_yaxes(gridcolor=C["grid"], zeroline=False, showline=False, tickfont=dict(color=C["muted"]), ticks="", fixedrange=True)
    return fig


def line_ghost(x, current, hover, name, ghost=None, ghost_hover=None, ghost_name="Tahun-1", height=300, ticks=None) -> go.Figure:
    """Selected period in blue; with ghost, the previous year as a pale grey line behind it."""
    fig = go.Figure()
    if ghost is not None:
        fig.add_trace(go.Scatter(x=x, y=ghost, name=ghost_name, mode="lines", line=dict(color=C["grey"], width=1.5),
                                 customdata=ghost_hover, hovertemplate=f"{ghost_name}: %{{customdata}}<extra></extra>"))
    fig.add_trace(go.Scatter(x=x, y=current, name=name, mode="lines+markers", line=dict(color=C["blue"], width=2.5),
                             marker=dict(size=7, color=C["blue"], line=dict(color="#ffffff", width=1.5)),
                             customdata=hover, hovertemplate=f"{name}: <b>%{{customdata}}</b><extra></extra>"))
    _base(fig, height, legend=ghost is not None)
    fig.update_layout(hovermode="x unified")
    if ticks:
        fig.update_yaxes(tickvals=ticks[0], ticktext=ticks[1])
    return fig


def bar_ghost(x, current, hover, name, ghost=None, ghost_hover=None, ghost_name="Tahun-1", height=260, ref=None) -> go.Figure:
    """Columns for the selected period; with ghost, the previous year as a wider pale column behind each one."""
    fig = go.Figure()
    if ghost is not None:
        fig.add_trace(go.Bar(x=x, y=ghost, name=ghost_name, width=0.8, marker=dict(color=C["ghost"], cornerradius=3),
                             customdata=ghost_hover, hovertemplate=f"{ghost_name}: %{{customdata}}<extra></extra>"))
    fig.add_trace(go.Bar(x=x, y=current, name=name, width=0.42 if ghost is not None else 0.55, marker=dict(color=C["blue"], cornerradius=3),
                         customdata=hover, hovertemplate=f"{name}: <b>%{{customdata}}</b><extra></extra>"))
    _base(fig, height, legend=ghost is not None)
    fig.update_layout(barmode="overlay", hovermode="x unified")
    if ref is not None:
        fig.add_hline(y=ref[0], line_width=1, line_color=C["muted"], annotation_text=ref[1], annotation_position="top left",
                      annotation_font=dict(color=C["muted"], size=11))
    return fig


def hbar(names, values, labels, colors, xrange, height=None) -> go.Figure:
    """Ranked horizontal bars, value at the tip. A negative range draws a zero line and keeps labels right of it."""
    diverging = xrange[0] < 0
    fig = go.Figure(go.Bar(
        y=names, x=values, orientation="h", marker=dict(color=colors, cornerradius=3),
        text=None if diverging else labels, textposition="outside", cliponaxis=False,
        textfont=dict(family=FONT, color=C["ink"], size=12), customdata=labels,
        hovertemplate="%{y}: <b>%{customdata}</b><extra></extra>"))
    _base(fig, height or len(names) * ROW + 12)
    fig.update_layout(bargap=0.38)
    fig.update_yaxes(autorange="reversed", showgrid=False, tickfont=dict(color=C["ink"]), automargin=True)
    fig.update_xaxes(visible=False, range=xrange)
    if diverging:
        fig.add_vline(x=0, line_width=1, line_color=C["muted"])
        for name, v, lab in zip(names, values, labels):
            fig.add_annotation(x=max(v, 0), y=name, text=lab, xanchor="left", xshift=6, showarrow=False,
                               font=dict(family=FONT, color=C["ink"], size=12))
    return fig


def grouped(labels, series, height=280) -> go.Figure:
    """Grouped columns; series = [(name, values, color, text)]."""
    fig = go.Figure([go.Bar(name=n, x=labels, y=v, marker=dict(color=c, cornerradius=3), text=t, textposition="outside", cliponaxis=False,
                            textfont=dict(family=FONT, color=C["ink"], size=12), customdata=t,
                            hovertemplate="%{x} · " + n + ": <b>%{customdata}</b><extra></extra>") for n, v, c, t in series])
    _base(fig, height, legend=True)
    fig.update_layout(bargap=0.35, bargroupgap=0.12)
    fig.update_yaxes(visible=False)
    fig.update_xaxes(tickfont=dict(color=C["ink"], size=12))
    return fig


def lines(x, series, height=260, yrange=None, suffix="") -> go.Figure:
    """Plain multi-line chart with end labels; series = [(name, values, color, hover)]."""
    fig = go.Figure()
    for name, ys, color, hover in series:
        fig.add_trace(go.Scatter(x=x, y=ys, name=name, mode="lines", line=dict(color=color, width=2), customdata=hover,
                                 hovertemplate=f"{name}: <b>%{{customdata}}</b><extra></extra>"))
        fig.add_annotation(x=x[-1], y=ys[-1], text=hover[-1], xanchor="left", xshift=6, showarrow=False,
                           font=dict(family=FONT, color=C["ink"], size=12))
    _base(fig, height, legend=len(series) > 1)
    fig.update_layout(hovermode="x unified", margin=dict(r=48))
    fig.update_yaxes(range=yrange, ticksuffix=suffix)
    return fig


def lorenz(x, y, height=260) -> go.Figure:
    fig = go.Figure([
        go.Scatter(x=[0, 100], y=[0, 100], mode="lines", line=dict(color=C["muted"], width=1), hoverinfo="skip", name="Merata"),
        go.Scatter(x=x, y=y, mode="lines", line=dict(color=C["blue"], width=2.5), name="Lorenz",
                   hovertemplate="%{x}% pelanggan terkecil memegang <b>%{y:.1f}%</b> revenue<extra></extra>"),
    ])
    _base(fig, height)
    fig.update_layout(margin=dict(r=24, b=8))
    fig.update_xaxes(range=[0, 100], dtick=25, ticksuffix="%", title=dict(text="% pelanggan, dari terkecil", font=dict(size=11, color=C["muted"])))
    fig.update_yaxes(range=[0, 100], dtick=25, ticksuffix="%")
    fig.add_annotation(x=99, y=y[99], text="1% teratas = 31% revenue", showarrow=True, arrowcolor=C["muted"], ax=-90, ay=-6,
                       font=dict(family=FONT, size=12, color=C["ink"]))
    return fig


def dumbbell(names, actual, predicted, height=300) -> go.Figure:
    """Actual vs model-predicted customers per country (gravity model, deck slide 09)."""
    fig = go.Figure()
    for n, a, p in zip(names, actual, predicted):
        fig.add_trace(go.Scatter(x=[a, p], y=[n, n], mode="lines", line=dict(color=C["line"], width=3), showlegend=False, hoverinfo="skip"))
    marker = dict(size=10, line=dict(color="#ffffff", width=1.5))
    fig.add_trace(go.Scatter(x=predicted, y=names, mode="markers", name="prediksi model", marker=dict(color=C["blue_soft"], **marker),
                             hovertemplate="%{y}: prediksi <b>%{x}</b><extra></extra>"))
    fig.add_trace(go.Scatter(x=actual, y=names, mode="markers", name="aktual", marker=dict(color=C["blue"], **marker),
                             hovertemplate="%{y}: aktual <b>%{x}</b><extra></extra>"))
    _base(fig, height, legend=True)
    fig.update_yaxes(autorange="reversed", showgrid=False, tickfont=dict(color=C["ink"]))
    fig.update_xaxes(range=[0, 115], showgrid=True, gridcolor=C["grid"], title=dict(text="pelanggan", font=dict(size=11, color=C["muted"])))
    return fig
