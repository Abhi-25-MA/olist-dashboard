import pandas as pd
import plotly.graph_objects as go

from styles import C

FONT = "Poppins, sans-serif"


def _layout(fig, title, height):
    fig.update_layout(
        title=dict(
            text=f"<b>{title}</b>", x=0.04, y=0.94, xanchor="left",
            font=dict(size=16, color="white"),
        ),
        height=height,
        paper_bgcolor=C["card"],
        plot_bgcolor=C["card"],
        font=dict(family=FONT, color=C["text"], size=12),
        margin=dict(l=20, r=20, t=70, b=30),
        legend=dict(
            orientation="h", y=1.13, x=1, xanchor="right",
            bgcolor="rgba(0,0,0,0)",
        ),
    )
    return fig


def _months(df):
    return pd.date_range(df["purchase_month"].min(), df["purchase_month"].max(), freq="MS")


# ---------------------------------------------------------------
# 1. Orders Created vs Orders Delivered  (big line chart)
# ---------------------------------------------------------------
def created_vs_delivered(df):
    months = _months(df)
    created = df.groupby("purchase_month").size().reindex(months, fill_value=0)
    delivered = (
        df.dropna(subset=["delivered_month"])
        .groupby("delivered_month").size()
        .reindex(months, fill_value=0)
    )

    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=months, y=delivered, name="Orders Delivered", mode="lines",
        line=dict(color=C["blue"], width=3, shape="spline"),
    ))
    fig.add_trace(go.Scatter(
        x=months, y=created, name="Orders Created", mode="lines",
        line=dict(color=C["purple"], width=3, dash="dot", shape="spline"),
    ))

    # Glowing "Max" marker like the reference
    peak_x, peak_y = delivered.idxmax(), int(delivered.max())
    fig.add_trace(go.Scatter(
        x=[peak_x], y=[peak_y], mode="markers", showlegend=False, hoverinfo="skip",
        marker=dict(size=14, color=C["cyan"],
                    line=dict(color="rgba(18,229,224,0.35)", width=8)),
    ))
    fig.add_annotation(
        x=peak_x, y=peak_y, text=f"Max = {peak_y:,}",
        showarrow=True, arrowhead=0, arrowcolor=C["purple"], ax=0, ay=-45,
        bgcolor=C["purple"], font=dict(color="white", size=13), borderpad=6,
    )

    fig.update_xaxes(showgrid=True, gridcolor=C["grid"], tickformat="%b %y", zeroline=False)
    fig.update_yaxes(showgrid=True, gridcolor=C["grid"], zeroline=False)
    fig.update_layout(hovermode="x unified")
    return _layout(fig, "Orders Created vs Orders Delivered", 380)


# ---------------------------------------------------------------
# 2. Actual vs Promised delivery time  (area chart, right column)
# ---------------------------------------------------------------
def delivery_area(df):
    g = df.groupby("purchase_month").agg(
        actual=("delivery_days", "mean"),
        promised=("estimated_days", "mean"),
    ).dropna()

    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=g.index, y=g["promised"], name="Promised (days)", mode="lines",
        line=dict(color=C["violet"], width=2, shape="spline"),
        fill="tozeroy", fillcolor="rgba(157,107,246,0.30)",
    ))
    fig.add_trace(go.Scatter(
        x=g.index, y=g["actual"], name="Actual (days)", mode="lines",
        line=dict(color=C["blue"], width=3, shape="spline"),
        fill="tozeroy", fillcolor="rgba(74,168,232,0.30)",
    ))

    peak_x, peak_y = g["actual"].idxmax(), float(g["actual"].max())
    fig.add_trace(go.Scatter(
        x=[peak_x], y=[peak_y], mode="markers", showlegend=False, hoverinfo="skip",
        marker=dict(size=13, color=C["blue"],
                    line=dict(color="rgba(74,168,232,0.35)", width=8)),
    ))
    fig.add_annotation(
        x=peak_x, y=peak_y,
        text=f"{peak_x:%d %b %Y}<br><b>{peak_y:.1f} days</b>",
        showarrow=True, arrowhead=0, arrowcolor=C["cyan"], ax=0, ay=-50,
        bgcolor="#1bbfd0", font=dict(color="white", size=12), borderpad=6,
    )

    fig.update_xaxes(showgrid=False, tickformat="%b %y", zeroline=False)
    fig.update_yaxes(showgrid=False, zeroline=False, visible=False, range=[0, peak_y * 1.5])
    fig.update_layout(hovermode="x unified")
    return _layout(fig, "Actual vs Promised Delivery Time", 420)


# ---------------------------------------------------------------
# 3. Orders by payment type  (donut)
# ---------------------------------------------------------------
def payment_donut(df):
    s = df["payment_type"].dropna()
    s = s[s != "not_defined"].value_counts()
    labels = s.index.str.replace("_", " ").str.title()

    fig = go.Figure(go.Pie(
        labels=labels, values=s.values, hole=0.62, sort=False,
        domain=dict(x=[0, 0.68]),
        marker=dict(
            colors=["#0a8bff", C["cyan"], "#1a4bff", "#14739c"][: len(s)],
            line=dict(color=C["card"], width=3),
        ),
        textinfo="percent", textfont=dict(color="#0b1020", size=13),
    ))
    _layout(fig, "Orders by Payment Type", 300)
    fig.update_layout(legend=dict(
        orientation="v", x=0.74, y=0.5, xanchor="left", yanchor="middle",
        font=dict(size=13, color="white"),
    ))
    return fig


# ---------------------------------------------------------------
# 4. On-time vs Late deliveries  (donut with center text)
# ---------------------------------------------------------------
def ontime_donut(df):
    d = df.dropna(subset=["is_late"])
    late = int(d["is_late"].sum())
    total = len(d)
    on_time = total - late

    fig = go.Figure(go.Pie(
        labels=[f"{on_time / total:.1%}  On-time", f"{late / total:.1%}  Late"],
        values=[on_time, late], hole=0.72, sort=False, direction="clockwise",
        domain=dict(x=[0, 0.62]),
        marker=dict(colors=[C["pink"], C["purple"]], line=dict(color=C["card"], width=3)),
        textinfo="none",
    ))
    fig.add_annotation(
        x=0.31, y=0.5, xref="paper", yref="paper", showarrow=False,
        text=f"Late Orders<br><b style='font-size:20px'>{late:,}</b>",
        font=dict(size=14, color="white"),
    )
    _layout(fig, "On-time vs Late Deliveries", 300)
    fig.update_layout(legend=dict(
        orientation="v", x=0.68, y=0.5, xanchor="left", yanchor="middle",
        font=dict(size=13, color="white"),
    ))
    return fig


# ---------------------------------------------------------------
# 5. Orders per weekday  (bar chart, right column)
# ---------------------------------------------------------------
def weekday_bar(df):
    order = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
    s = df["weekday"].value_counts().reindex(order, fill_value=0)

    fig = go.Figure(go.Bar(
        x=order, y=s.values,
        marker=dict(
            color=s.values,
            colorscale=[[0, "#6a5de0"], [1, "#12e5e0"]],
            line=dict(width=0),
        ),
        hovertemplate="%{x}: %{y:,} orders<extra></extra>",
    ))
    fig.update_layout(bargap=0.45)
    fig.update_xaxes(showgrid=False, zeroline=False)
    fig.update_yaxes(showgrid=True, gridcolor=C["grid"], zeroline=False)
    return _layout(fig, "Number of Orders / Week Day", 440)