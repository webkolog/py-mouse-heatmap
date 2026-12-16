# PY Mouse Heatmap

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python Version](https://img.shields.io/badge/python-3.8%2B-blue.svg)](https://www.python.org/)
[![Python Tests](https://github.com/webkolog/py-mouse-heatmap/actions/workflows/python-tests.yml/badge.svg)](https://github.com/webkolog/py-mouse-heatmap/actions/workflows/python-tests.yml)
[![GitHub Release](https://img.shields.io/github/v/release/webkolog/py-mouse-heatmap?color=blue)](https://github.com/webkolog/py-mouse-heatmap/releases)
[![GitHub Downloads](https://img.shields.io/github/downloads/webkolog/py-mouse-heatmap/total.svg?cacheSeconds=300)](https://github.com/webkolog/py-mouse-heatmap/releases)
![GitHub Downloads](https://img.shields.io/github/downloads/webkolog/py-mouse-heatmap/total.svg)


**Version:** 1.0

**Created Date:** 2026-12-16

**Last Updated:** 2026-12-16

**Compatibility:** Python 3.8+

**Created By:** Ali Candan ([@webkolog](https://github.com/webkolog))

**Website:** [http://webkolog.net](http://webkolog.net)

**Copyright:** (c) 2026 Ali Candan

**License:** MIT License ([http://mit-license.org](http://mit-license.org))

---

**PY Mouse Heatmap** is a simple and extensible Python script built with Matplotlib that visualizes 2D coordinate points as a hexagonal bin heatmap (`hexbin`). It includes a density colorbar and can be adapted for synthetic testing, cursor tracking logs, or UI/UX spatial distribution analysis.

## Installation

Clone the repository and install the required dependency (`matplotlib`):

```bash
git clone https://github.com/webkolog/py-mouse-heatmap.git
cd py-mouse-heatmap
pip install matplotlib

```

## Usage

### Run the Example Script

Execute `py-mouse-heatmap.py` directly to generate a sample heatmap from 200 random `(x, y)` coordinates in the `0–100` range:

```bash
python py-mouse-heatmap.py

```

### Core Plotting Logic

```python
import matplotlib.pyplot as plt
import random

x = [random.randint(0, 100) for _ in range(200)]
y = [random.randint(0, 100) for _ in range(200)]

plt.hexbin(x, y, gridsize=20, cmap="inferno")
plt.colorbar(label="Density")
plt.title("Mouse Heatmap Example")
plt.show()

```

* `x` and `y`: Lists or sequences of horizontal and vertical coordinate values.
* `gridsize`: Controls the number of hexagonal bins along the x-axis (higher values create finer bins).
* `cmap`: Matplotlib colormap name (e.g., `"inferno"`, `"magma"`, `"viridis"`, `"plasma"`).

## Customization Options

### Adjusting Bin Resolution (`gridsize`)

```python
# Coarser bins for broader spatial clusters
plt.hexbin(x, y, gridsize=10, cmap="inferno")

# Finer bins for higher spatial detail
plt.hexbin(x, y, gridsize=35, cmap="inferno")

```

### Changing Colormaps (`cmap`)

```python
plt.hexbin(x, y, gridsize=20, cmap="viridis")
plt.colorbar(label="Point Density")
plt.show()

```

### Using Custom Mouse Coordinates

Replace the random coordinate generators with your own logged or tracked coordinates:

```python
import matplotlib.pyplot as plt

# Example tracked mouse positions (x, y)
x = [12, 15, 14, 48, 52, 50, 51, 80, 82, 79]
y = [20, 22, 19, 60, 63, 61, 62, 30, 28, 31]

plt.hexbin(x, y, gridsize=15, cmap="inferno", mincnt=1)
plt.colorbar(label="Click / Hover Density")
plt.title("Custom Mouse Heatmap")
plt.xlabel("X Coordinate")
plt.ylabel("Y Coordinate")
plt.show()

```

### Saving the Figure to an Image File

Instead of only displaying the interactive window with `plt.show()`, save the plot to disk using `plt.savefig()`:

```python
plt.hexbin(x, y, gridsize=20, cmap="inferno")
plt.colorbar(label="Density")
plt.title("Mouse Heatmap Example")
plt.savefig("mouse_heatmap.png", dpi=300, bbox_inches="tight")

```

## Dependencies

* **Python 3.8+**
* **Matplotlib** (`pip install matplotlib`)
* Python standard library (`random`) for the sample data generator

## License

This **PY Mouse Heatmap** project is open-source software licensed under the [MIT license](https://mit-license.org/).

```text
MIT License

Copyright (c) 2026 Ali Candan

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

```

## Contributing

Contributions are welcome! If you find any bugs or have suggestions for improvements, please `feel free to open an issue or submit a pull request on the GitHub repository.`

## Support

For any questions or support regarding **PY Mouse Heatmap**, you can refer to the project's GitHub repository or contact the author.
