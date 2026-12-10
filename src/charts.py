"""Plotly charts of the dashboard (one style for all the charts)."""
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

from src.style import BLUE, CATEGORICAL, MUTED, NAVY

FONT = dict(family="Inter, sans-serif", size=13, color=NAVY)


def _layout(fig, title, height=380, legend=False):
    fig.update_layout(
        title=dict(text=title, font=dict(size=16, color=NAVY), x=0, xanchor="left"),
        font=FONT, height=height, margin=dict(l=10, r=20, t=55, b=10),
        paper_bgcolor="#ffffff", plot_bgcolor="#ffffff", showlegend=legend,
        hoverlabel=dict(bgcolor="#ffffff", bordercolor="#e6ebf2", font=dict(family="Inter, sans-serif", color=NAVY)),
        legend=dict(orientation="h", yanchor="bottom", y=1.0, xanchor="right", x=1),
    )
    fig.update_xaxes(showgrid=False, linecolor="#e6ebf2", tickfont=dict(color=MUTED), title_font=dict(color=MUTED))
    fig.update_yaxes(gridcolor="#eef1f6", zeroline=False, tickfont=dict(color=MUTED), title_font=dict(color=MUTED))
    return fig


def bar_h(series, title, value_label, fmt=",.0f", suffix=""):
    """Horizontal bars, biggest on top. series: index = labels, values = numbers."""
    s = series.sort_values()
    fig = go.Figure(go.Bar(
        x=s.values, y=s.index.astype(str), orientation="h", marker=dict(color=BLUE, cornerradius=4),
        text=[f"{v:{fmt}}{suffix}".replace(",", " ") for v in s.values], textposition="outside",
        textfont=dict(color=MUTED, size=12), cliponaxis=False,
        hovertemplate="<b>%{y}</b><br>" + value_label + ": %{x:" + fmt + "}" + suffix + "<extra></extra>"))
    fig = _layout(fig, title, height=max(300, 32 * len(s) + 90))
    fig.update_layout(margin=dict(l=10, r=70, t=55, b=10), bargap=0.35 if len(s) > 3 else 0.55)
    fig.update_xaxes(showticklabels=False, title=None)
    fig.update_yaxes(showgrid=False, title=None)
    return fig


def bar_v(series, title, x_label, y_label, fmt=",.0f"):
    fig = go.Figure(go.Bar(
        x=series.index, y=series.values, marker=dict(color=BLUE, cornerradius=4),
        hovertemplate="<b>" + x_label + " %{x}</b><br>" + y_label + ": %{y:" + fmt + "}<extra></extra>"))
    fig = _layout(fig, title)
    fig.update_layout(bargap=0.25)
    fig.update_xaxes(title=x_label)
    fig.update_yaxes(title=y_label)
    return fig


def line(series, title, x_label, y_label, fmt=",.0f"):
    fig = go.Figure(go.Scatter(
        x=series.index, y=series.values, mode="lines+markers", line=dict(color=BLUE, width=2),
        marker=dict(size=8, color=BLUE, line=dict(color="#ffffff", width=2)),
        hovertemplate="<b>" + x_label + " %{x}</b><br>" + y_label + ": %{y:" + fmt + "}<extra></extra>"))
    fig = _layout(fig, title)
    fig.update_layout(hovermode="x unified")
    fig.update_xaxes(title=x_label, showspikes=True, spikecolor="#cbd5e1", spikethickness=1, spikedash="solid")
    fig.update_yaxes(title=y_label)
    return fig


def histogram(values, title, x_label, caveat):
    fig = go.Figure(go.Histogram(
        x=values, nbinsx=40, marker=dict(color=BLUE, line=dict(color="#ffffff", width=2)),
        hovertemplate=x_label + ": %{x}<br>Listings: %{y}<extra></extra>"))
    fig = _layout(fig, title)
    fig.update_xaxes(title=x_label)
    fig.update_yaxes(title="Listings")
    fig.add_annotation(text=caveat, xref="paper", yref="paper", x=1, y=1.02, showarrow=False,
                       xanchor="right", yanchor="bottom", font=dict(size=11, color=MUTED))
    return fig


def donut(series, title):
    """Shares of a few categories (3 colors max, the rest goes to 'Other')."""
    s = series.sort_values(ascending=False)
    if len(s) > 3:
        s = pd.concat([s.iloc[:2], pd.Series({"Other": s.iloc[2:].sum()})])
    colors = CATEGORICAL[:len(s) - 1] + (["#94a3b8"] if "Other" in s.index else CATEGORICAL[len(s) - 1:len(s)])
    fig = go.Figure(go.Pie(
        labels=s.index, values=s.values, hole=0.62, sort=False, direction="clockwise",
        marker=dict(colors=colors, line=dict(color="#ffffff", width=2)),
        texttemplate="%{label}<br>%{percent:.1%}", textposition="outside", textfont=dict(color=NAVY),
        hovertemplate="<b>%{label}</b><br>%{value:,} listings · %{percent}<extra></extra>"))
    fig = _layout(fig, title, height=400, legend=True)
    fig.update_layout(margin=dict(l=40, r=40, t=80, b=70), legend=dict(orientation="h", y=-0.18, x=0.5, xanchor="center"))
    return fig


def scatter(df, title):
    d = df.dropna(subset=["mileage", "price"])
    d = d[(d["mileage"] > 0) & (d["mileage"] <= d["mileage"].quantile(0.99)) & (d["price"] <= d["price"].quantile(0.99))]
    if len(d) > 4000:
        d = d.sample(4000, random_state=1)
    fig = px.scatter(d, x="mileage", y="price", hover_data={"brand": True, "model": True, "year": True})
    fig.update_traces(marker=dict(size=8, color=BLUE, opacity=0.45, line=dict(color="#ffffff", width=1)),
                      hovertemplate="<b>%{customdata[0]} %{customdata[1]}</b> (%{customdata[2]})<br>"
                                    "Mileage: %{x:,.0f} km<br>Price: %{y:,.0f} FCFA<extra></extra>")
    fig = _layout(fig, title)
    fig.update_xaxes(title="Mileage (km)")
    fig.update_yaxes(title="Price (FCFA)")
    fig.add_annotation(text="Top 1% of prices and mileages hidden", xref="paper", yref="paper", x=1, y=1.02,
                       showarrow=False, xanchor="right", yanchor="bottom", font=dict(size=11, color=MUTED))
    return fig
