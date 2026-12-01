"""Plotly chart builders with the deck's look (thin bars, 4px rounded ends, hairline grid, Manrope)."""
import plotly.graph_objects as go

from .ui import C

FONT = "Manrope, system-ui, sans-serif"
ROW = 34  # px per bar row in horizontal bar charts: keeps bars about 18px thick


def _base(fig: go.Figure, height: int, legend: bool = False, top: int = 8) -> go.Figure:
    fig.update_layout(
        height=height, margin=dict(l=4, r=8, t=top, b=4), bargap=0.45,
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="#ffffff",
        font=dict(family=FONT, color=C["ink"], size=12), showlegend=legend,
        legend=dict(orientation="h", x=0, y=1.02, xanchor="left", yanchor="bottom", font=dict(color=C["muted"], size=12)),
        hoverlabel=dict(bgcolor="#ffffff", bordercolor=C["line"], font=dict(family=FONT, color=C["ink"], size=13)),
    )
    fig.update_xaxes(showgrid=False, zeroline=False, linecolor=C["line"], tickfont=dict(color=C["muted"]), ticks="", fixedrange=True)
    fig.update_yaxes(gridcolor=C["grid"], gridwidth=1, zeroline=False, linecolor=C["line"], tickfont=dict(color=C["muted"]), ticks="", fixedrange=True)
    return fig


def hbar(names, values, colors, labels, xrange, hover=None) -> go.Figure:
    """Ranked horizontal bars. With a negative range the labels sit just right of the zero line."""
    diverging = xrange[0] < 0
    fig = go.Figure(go.Bar(
        y=names, x=values, orientation="h", marker=dict(color=colors, cornerradius=4),
        text=None if diverging else labels, textposition="outside", cliponaxis=False,
        textfont=dict(family=FONT, color=C["ink"], size=12),
        customdata=hover or labels, hovertemplate="%{y}<br><b>%{customdata}</b><extra></extra>"))
    _base(fig, height=len(names) * ROW + 16)
    fig.update_yaxes(autorange="reversed", showgrid=False, tickfont=dict(color=C["ink"]), automargin=True)
    fig.update_xaxes(visible=False, range=xrange)
    if diverging:
        fig.add_vline(x=0, line_width=1, line_color=C["muted"])
        for name, v, lab in zip(names, values, labels):
            fig.add_annotation(x=max(v, 0), y=name, text=lab, xanchor="left", xshift=6, showarrow=False,
                               font=dict(family=FONT, color=C["ink"], size=12))
    return fig


def vbar(labels, values, colors, text, height, yrange=None, ref=None, hover=None) -> go.Figure:
    """Columns with labels on the caps (pass "" to leave a column unlabelled) and an optional reference line."""
    fig = go.Figure(go.Bar(
        x=labels, y=values, marker=dict(color=colors, cornerradius=4), text=text, textposition="outside", cliponaxis=False,
        textfont=dict(family=FONT, color=C["ink"], size=12, weight=700),
        customdata=hover or text, hovertemplate="%{x}<br><b>%{customdata}</b><extra></extra>"))
    _base(fig, height, top=20)
    fig.update_yaxes(visible=False, range=yrange)
    if ref is not None:
        fig.add_hline(y=ref[0], line_width=1, line_color=C["muted"],
                      annotation_text=ref[1], annotation_position="top right", annotation_font=dict(color=C["muted"], size=11))
    return fig


def grouped(labels, series, height) -> go.Figure:
    """Grouped columns; series = [(name, values, color, text)]."""
    fig = go.Figure([go.Bar(name=n, x=labels, y=v, marker=dict(color=c, cornerradius=4), text=t, textposition="outside",
                            cliponaxis=False, textfont=dict(family=FONT, color=C["ink"], size=12, weight=700),
                            hovertemplate="%{x} · " + n + ": <b>%{text}</b><extra></extra>") for n, v, c, t in series])
    _base(fig, height, legend=True, top=34)
    fig.update_layout(bargap=0.35, bargroupgap=0.1)
    fig.update_yaxes(visible=False)
    fig.update_xaxes(tickfont=dict(color=C["ink"], size=13, weight=700))
    return fig


def lines(x, series, height, ytick=None, yrange=None, end_labels=False, annotate=None, legend=True) -> go.Figure:
    """Line chart; series = [(name, values, color, hover_text)]. annotate = (x, y, text) callout."""
    fig = go.Figure()
    for name, ys, color, hover in series:
        fig.add_trace(go.Scatter(
            x=x, y=ys, name=name, mode="lines", line=dict(color=color, width=2),
            customdata=hover, hovertemplate=f"%{{x}} · {name}: <b>%{{customdata}}</b><extra></extra>"))
        if end_labels:
            fig.add_annotation(x=x[-1], y=ys[-1], text=f"<b>{hover[-1]}</b>", xanchor="left", xshift=8, showarrow=False,
                               font=dict(family=FONT, color=C["ink"], size=12))
    _base(fig, height, legend=legend and len(series) > 1, top=34 if legend and len(series) > 1 else 12)
    fig.update_layout(hovermode="x unified")
    fig.update_yaxes(range=yrange, tickformat=ytick)
    if annotate:
        ax, ay, text = annotate
        fig.add_trace(go.Scatter(x=[ax], y=[ay], mode="markers", showlegend=False, hoverinfo="skip",
                                 marker=dict(size=10, color=C["blue"], line=dict(color="#ffffff", width=2))))
        fig.add_annotation(x=ax, y=ay, text=f"<b>{text}</b>", showarrow=True, arrowcolor=C["blue"], arrowwidth=1, ax=-70, ay=-26,
                           bgcolor="#ffffff", bordercolor=C["blue"], borderwidth=1.5, borderpad=5,
                           font=dict(family=FONT, color=C["ink"], size=12))
    return fig


def lorenz(x, y, height) -> go.Figure:
    fig = go.Figure([
        go.Scatter(x=[0, 100], y=[0, 100], mode="lines", line=dict(color=C["grey"], width=1), hoverinfo="skip", name="Merata"),
        go.Scatter(x=x, y=y, mode="lines", line=dict(color=C["blue"], width=2), name="Lorenz",
                   hovertemplate="%{x}% pelanggan terkecil memegang <b>%{y:.1f}%</b> revenue<extra></extra>"),
    ])
    _base(fig, height, top=12)
    fig.update_layout(margin=dict(r=24))
    fig.update_xaxes(range=[0, 100], dtick=25, ticksuffix="%", title=dict(text="% pelanggan (terkecil → terbesar)", font=dict(size=11, color=C["muted"])))
    fig.update_yaxes(range=[0, 100], dtick=25, ticksuffix="%")
    fig.add_annotation(x=99, y=y[99], text="<b>1% teratas = 31%</b>", showarrow=True, arrowcolor=C["blue"], ax=-80, ay=-10,
                       bgcolor="#ffffff", bordercolor=C["blue"], borderwidth=1.5, borderpad=4, font=dict(family=FONT, size=12, color=C["ink"]))
    return fig


def dumbbell(names, actual, predicted, height) -> go.Figure:
    """Actual vs model-predicted customers per country (deck slide 09)."""
    fig = go.Figure()
    for n, a, p in zip(names, actual, predicted):
        fig.add_trace(go.Scatter(x=[a, p], y=[n, n], mode="lines", line=dict(color=C["line"], width=3), showlegend=False, hoverinfo="skip"))
    marker = dict(size=11, line=dict(color="#ffffff", width=2))
    fig.add_trace(go.Scatter(x=predicted, y=names, mode="markers", name="prediksi model", marker=dict(color=C["grey"], **marker),
                             hovertemplate="%{y}: prediksi <b>%{x}</b><extra></extra>"))
    fig.add_trace(go.Scatter(x=actual, y=names, mode="markers", name="aktual", marker=dict(color=C["blue"], **marker),
                             hovertemplate="%{y}: aktual <b>%{x}</b><extra></extra>"))
    _base(fig, height, legend=True, top=34)
    fig.update_yaxes(autorange="reversed", showgrid=False, tickfont=dict(color=C["ink"]))
    fig.update_xaxes(range=[0, 120], showgrid=True, gridcolor=C["grid"])
    return fig
