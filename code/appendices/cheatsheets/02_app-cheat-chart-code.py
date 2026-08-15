# Choose a first-pass chart from variable roles
# Appendix (eda-cheatsheets), listing lst:app-cheat-chart-code

def first_chart(x_role: str, y_role: str | None = None) -> str:
    pair = (x_role, y_role)
    choices = {
        ("numeric", None): "histogram + ECDF",
        ("category", None): "sorted bar or dot plot",
        ("time", "numeric"): "line chart with incomplete tail marked",
        ("numeric", "numeric"): "scatter, hexbin, or density contour",
        ("category", "numeric"): "boxen plot plus group counts",
        ("category", "category"): "crosstab heatmap with counts",
    }
    return choices.get(pair, "profile first, then choose the chart")
