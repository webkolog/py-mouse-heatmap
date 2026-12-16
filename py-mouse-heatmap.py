import random
import matplotlib.pyplot as plt


def generate_sample_coordinates(count=200, min_val=0, max_val=100, seed=None):
    rng = random.Random(seed)
    x = [rng.randint(min_val, max_val) for _ in range(count)]
    y = [rng.randint(min_val, max_val) for _ in range(count)]
    return x, y


def create_mouse_heatmap(
    x,
    y,
    gridsize=20,
    cmap="inferno",
    title="Mouse Heatmap Example",
    colorbar_label="Density",
    save_path=None,
    show=True,
):
    if len(x) != len(y):
        raise ValueError("x and y must have the same length.")

    fig, ax = plt.subplots()
    hb = ax.hexbin(x, y, gridsize=gridsize, cmap=cmap)
    fig.colorbar(hb, ax=ax, label=colorbar_label)
    ax.set_title(title)

    if save_path:
        fig.savefig(save_path, dpi=150, bbox_inches="tight")

    if show:
        plt.show()

    return fig, ax, hb


if __name__ == "__main__":
    sample_x, sample_y = generate_sample_coordinates(count=200, min_val=0, max_val=100)
    create_mouse_heatmap(sample_x, sample_y, gridsize=20, cmap="inferno", show=True)