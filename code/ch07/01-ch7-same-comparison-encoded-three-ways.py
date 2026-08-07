# Extracted from chapters/7/chapter7.tex:86-112
# Label: lst:ch7-same-comparison-encoded-three-ways
# Caption: The same comparison, encoded three ways

import matplotlib.pyplot as plt

site_median = (readings.query("sensor == 'oxygen'")
                       .groupby("site_id", observed=True)["value"]
                       .median().sort_values())

fig, axes = plt.subplots(1, 3, figsize=(13, 4))

# Rank 1: position on a common scale. Sorted, so rank is readable too.
axes[0].plot(site_median.to_numpy(), range(len(site_median)),
             "o", color="#31688e")
axes[0].set_yticks(range(len(site_median)))
axes[0].set_yticklabels(site_median.index, fontsize=7)
axes[0].set_title("Dot plot (position)")

# Rank 3: length. Honest only because the axis includes zero.
axes[1].barh(range(len(site_median)), site_median.to_numpy(), color="#31688e")
axes[1].set_xlim(0, site_median.max() * 1.05)
axes[1].set_title("Bar (length, zero-based)")

# Rank 6: colour saturation. Pattern is visible; values are not readable.
axes[2].imshow(site_median.to_numpy().reshape(-1, 1), aspect="auto",
               cmap="viridis")
axes[2].set_title("Heat strip (saturation)")
plt.tight_layout()
