# Linked exploration with Plotly, hover carrying identity
# Chapter 7, listing lst:ch7-linked-exploration-plotly

import plotly.express as px

fig = px.scatter(
    pen_day, x="temperature", y="oxygen_median",
    color="site_id",
    hover_data=["pen_id", "date", "oxygen_n"],   # identity on hover
    marginal_x="histogram", marginal_y="histogram",
)
fig.update_layout(height=500)
fig.show()

# The hover fields are the point. A static outlier is a dot; an
# interactive one is pen P-114 on 2025-03-02 with n=4 readings,
# which is a row you can go look at.
