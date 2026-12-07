import pandas as pd


def safe_mean(series):
    x = series.mean()
    return 0.0 if pd.isna(x) else float(x)


def fmt_days_hours(days):
    total_hours = int(round(days * 24))
    d, h = divmod(total_hours, 24)
    return [(str(d), "d"), (str(h), "h")]


def fmt_hours_minutes(hours):
    total_min = int(round(hours * 60))
    h, m = divmod(total_min, 60)
    return [(str(h), "h"), (str(m), "min")]


def money(x):
    if x >= 1e6:
        return f"R$ {x / 1e6:.2f}M"
    return f"R$ {x / 1e3:.1f}K"


def mom(series):
    """Month-over-month % change between the last two months."""
    s = series.dropna()
    if len(s) < 2 or s.iloc[-2] == 0:
        return 0.0
    return float((s.iloc[-1] / s.iloc[-2] - 1) * 100)


def kpi_card(label, parts, theme):
    """parts = [("12", "d"), ("4", "h")]  theme = 'purple' or 'teal'"""
    inner = "".join(
        f'<span class="value">{v}</span><span class="unit">{u}</span>' for v, u in parts
    )
    return (
        f'<div class="kpi {theme}"><div class="label">{label}</div>'
        f'<div class="row">{inner}</div></div>'
    )


def mini_card(icon, label, value, delta, icon_class):
    cls = "up" if delta >= 0 else "down"
    sign = "+" if delta >= 0 else ""
    return (
        f'<div class="mini"><div class="mini-left">'
        f'<div class="icon {icon_class}">{icon}</div>'
        f'<div><div class="mini-label">{label}</div>'
        f'<div class="mini-value">{value}</div></div></div>'
        f'<div class="badge {cls}">{sign}{delta:.0f}%</div></div>'
    )