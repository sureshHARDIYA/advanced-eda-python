# Extracted from chapters/7/chapter7.tex:568-582
# Label: lst:ch7-checking-figure-colourblind-greyscale-safety
# Caption: Checking a figure for colourblind and greyscale safety

def colour_check(fig, path_stub="fig"):
    """Save the figure in greyscale as a poverty check on colour use.

    If the greyscale version is unreadable, the figure depends entirely
    on hue, and roughly 8% of men will read it the same way the
    greyscale version reads. Encode with position, shape, or direct
    labels as well as colour.
    """
    fig.savefig(f"{path_stub}_colour.png", dpi=150)
    for ax in fig.axes:
        for line in ax.get_lines():
            line.set_color("black")
    fig.savefig(f"{path_stub}_grey.png", dpi=150)
