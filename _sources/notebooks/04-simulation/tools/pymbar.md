# Plot a PMF from PyMBAR

I already ran MBAR. Do I need to run the whole thing again just because I want to change the color of my plot?? Thankfully, no!!

In the [Claisen tutorial](../claisen.md) I saved the reaction coordinate, potential of mean force (PMF) and estimated uncertainty in `freefile_mbar`. To go from the individual windows to that file, see {ref}`the MBAR calculation <claisen-mbar>` and the {download}`mbar_pmf.py helper <../../../static/scripts/mbar_pmf.py>`.

## Plot the saved profile

Start in `claisen/pm3/` from my download. If you repeated the analysis, change `mbar` to `mbar_check`.

```python
import numpy as np
import matplotlib.pyplot as plt

x, pmf, error = np.loadtxt("mbar/freefile_mbar", unpack=True)
plt.errorbar(x, pmf, yerr=error, fmt="o-", color="#956bed", capsize=3)
plt.xlabel("C–C distance − O–C distance (Å)")
plt.ylabel("PMF (kcal/mol)")
plt.savefig("profile.png", dpi=300, bbox_inches="tight")
```

Look at the error bars on either side of the peak. Remember the gap between windows 11 and 12?? I wouldn't use the peak height to report a barrier without improving the sampling there.

## A few of my other plotting examples

These use files from a different project. Change the paths and labels to match your own data. I set the lowest of the first 10 bins to zero for each of these profiles because that's where my reference state is. Check where yours is before using the same numbers!

:::{dropdown} Compare WT and K866A

```python
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

Path("img").mkdir(exist_ok=True)
fig, ax = plt.subplots(figsize=(3.33, 2), dpi=300)
for system, color in [("k866a", "#956bed"), ("wt", "#ce1365")]:
    path = f"qmmm/{system}/mbar/freefile_mbar_allstep6"
    x, pmf, error = np.loadtxt(path, usecols=(0, 1, 2), unpack=True)
    pmf = pmf - pmf[:10].min()
    ax.plot(x, pmf, color=color, label=system.upper(), linewidth=0.8)
    ax.fill_between(x, pmf - error, pmf + error, color=color, alpha=0.4)

ax.set_xlabel("R1 − R2 (Å)")
ax.set_ylabel("PMF (kcal/mol)")
ax.grid(linestyle="--")
ax.tick_params(axis="both", direction="in")
ax.legend()
fig.savefig("img/pmf-mbar-wt-k866a.svg", bbox_inches="tight")
```

The shading shows the uncertainties saved in each file. Shifting the curves for plotting doesn't recalculate the uncertainty in a free energy difference.
:::

:::{dropdown} Make frames for a movie

Run this after the comparison above, using the same `fig` and `ax`. I move a line across the plot, saving one image at a time for [FFmpeg](../../softwares/ffmpeg.md). I picked equally spaced positions for this illustration. To follow a trajectory, use the measured reaction coordinate for each frame instead.

```python
Path("img/pmf").mkdir(exist_ok=True)
marker = ax.axvline(-1.85, color="black")
for frame, position in enumerate(np.linspace(-1.85, 2.15, 420)):
    marker.set_xdata([position, position])
    fig.savefig(f"img/pmf/pmf-mbar-wt-k866a-{frame:03d}.png")
plt.close(fig)
```
:::

:::{dropdown} How much does the profile change when I include more data?

Here I saved several estimates for K866A using successively longer portions of the same simulation. Adjust the filename pattern to match your estimates and check which files it picks up.

```python
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

profiles = sorted(Path("qmmm/k866a/mbar").glob("freefile_mbar*"))
print(profiles)
fig, ax = plt.subplots(figsize=(6.4, 3.6))
for path in profiles:
    x, pmf, error = np.loadtxt(path, usecols=(0, 1, 2), unpack=True)
    ax.errorbar(x, pmf - pmf[:10].min(), yerr=error, label=path.name)

ax.set_xlabel("R1 − R2 (Å)")
ax.set_ylabel("PMF (kcal/mol)")
ax.legend()
Path("img").mkdir(exist_ok=True)
fig.savefig("img/pmf-mbar-k866a-convergence.png", dpi=300, bbox_inches="tight")
```
:::
