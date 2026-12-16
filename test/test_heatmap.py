import importlib.util
from pathlib import Path
import matplotlib
import pytest

# GUI gerektirmeyen backend (headless ortamlar için güvenli)
matplotlib.use("Agg")
import matplotlib.pyplot as plt


def load_heatmap_module():
    repo_root = Path(__file__).resolve().parent.parent
    module_path = repo_root / "py-mouse-heatmap.py"
    spec = importlib.util.spec_from_file_location("py_mouse_heatmap", module_path)
    module = importlib.util.module_from_spec(spec)
    assert spec is not None and spec.loader is not None
    spec.loader.exec_module(module)
    return module


heatmap_mod = load_heatmap_module()


def test_generate_sample_coordinates():
    x, y = heatmap_mod.generate_sample_coordinates(count=50, min_val=0, max_val=100, seed=42)
    assert len(x) == 50
    assert len(y) == 50
    assert all(0 <= val <= 100 for val in x)
    assert all(0 <= val <= 100 for val in y)


def test_create_mouse_heatmap_returns_artists():
    x, y = heatmap_mod.generate_sample_coordinates(count=100, seed=123)
    fig, ax, hb = heatmap_mod.create_mouse_heatmap(
        x,
        y,
        gridsize=15,
        cmap="inferno",
        title="Test Heatmap",
        show=False,
    )
    assert fig is not None
    assert ax.get_title() == "Test Heatmap"
    assert len(hb.get_offsets()) > 0
    plt.close(fig)


def test_create_mouse_heatmap_saves_image(tmp_path):
    x, y = heatmap_mod.generate_sample_coordinates(count=60, seed=7)
    output_file = tmp_path / "heatmap_test.png"

    fig, _, _ = heatmap_mod.create_mouse_heatmap(
        x,
        y,
        gridsize=10,
        save_path=str(output_file),
        show=False,
    )
    assert output_file.exists()
    assert output_file.stat().st_size > 0
    plt.close(fig)


def test_create_mouse_heatmap_mismatched_lengths_raises():
    with pytest.raises(ValueError):
        heatmap_mod.create_mouse_heatmap([1, 2, 3], [1, 2], show=False)