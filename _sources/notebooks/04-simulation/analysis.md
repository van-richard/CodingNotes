# Analysis

## I have a movie.... now what??

Remember the [two oxygens](toc.md)? I want to know how often they got within 3 Å of each other. I could sit here and watch that movie over and over again....

Or I could count the frames!!

In the {ref}`first tutorial <measure-oxygens>` we used CPPTRAJ to save the frame number and the distance in `oo.dat`. If you just want to try this part, download {download}`my oo.dat <../../static/simulation/oo.dat>` and open a terminal in the folder where you saved it.

```bash
awk 'NR > 1 && $2 < 3' oo.dat
```

`NR > 1` skips the header and `$2 < 3` checks the **second column**. I got 6 frames out of 500 (1.2%). Did all six come from the same part of the trajectory??

## Let's plot it

Save this as `plot.py` next to `oo.dat`. I'm using Python with NumPy and Matplotlib. If you need them, activate [your environment](../03-python/python-conda-env.md) and run `conda install -c conda-forge numpy matplotlib`.

```python
import numpy as np
import matplotlib.pyplot as plt

frame, distance = np.loadtxt("oo.dat", unpack=True)
time_ps = frame * 0.2
close = distance < 3.0
print(frame[close].astype(int))
print(f"{close.sum()} out of {len(frame)} frames")

plt.plot(time_ps, distance, color="teal")
plt.axhline(3, color="gray", linestyle="--")
plt.scatter(time_ps[close], distance[close], color="darkorange", zorder=3)
plt.xlabel("Production time (ps)")
plt.ylabel("O–O distance (Å)")
plt.savefig("oxygens.png", dpi=200, bbox_inches="tight")
```

```bash
python plot.py
```

Open `oxygens.png`. Where are the orange dots? In my simulation I saved the coordinates every 100 steps and each step took 0.002 ps. That's where the `0.2` came from. If you used different settings, check `ntwx` and `dt` in your input file.

::::{dropdown} What did you get with your files?

```text
[ 30  37  79 320 323 329]
6 out of 500 frames
```

:::{figure} ../../static/images/simulation-oxygens.png
:width: 100%
:alt: Three orange dots just below 3 Å early in production, with three more around 64 to 66 ps.

Look closely at frame 79. I got 2.9998 Å. If I'd rounded everything to two decimal places **before** I counted, would I have missed that one??
:::

Look at the frame numbers. If the oxygens stay close for several frames, would you count that as several separate visits? All I've counted so far is how many **saved structures** meet my cutoff.

Compare [the structures at 34 and 64 ps](../00-quickstart/08BasicMD.md). If the distance changes, how much does the rest of the molecule move?
::::

## What else can I do with my trajectory?

| What I'm interested in | What I'd try |
| --- | --- |
| Make the trajectory smaller | [Strip the water and save the matching topology](tools/cpptraj-dry.md) |
| Compare each frame with the first one | [Root mean square deviation (RMSD)](tools/rmsd.md) |
| Compare frame 170 with frame 320 | [Pairwise RMSD](tools/2drmsd.md) |
| Find out which oxygen moved around more | [Root mean square fluctuation (RMSF)](tools/rmsf.md) |
| Find out where the water is | [Radial distribution function (RDF)](tools/rdf.md) |
| Look at the motions shared by several atoms | [Principal component analysis (PCA)](tools/pca.md) |
| Check the distances in each window | {ref}`Distance restraints <distance-analysis>` or {ref}`the Claisen windows <claisen-mbar>` |
| Plot a free energy profile I've already calculated | [Plot a PMF](tools/pymbar.md) |

For the PyTraj examples, try `python -c "import pytraj, numpy, matplotlib"` in your AmberTools environment first. If you get an import error, check [which Python you're using](../00-quickstart/04PythonConda.md). You can do the first distance measurement with just CPPTRAJ.

## Where are those Amber scripts again??

I keep my templates in [AmberAssist](https://github.com/van-richard/amberassist). The examples marked **AmberAssist** check the `main` branch when you open the page. If you're offline you'll see the copy from the site build. Check the paths, atom selections and units before you use one for your own system!

For a new ligand, I usually start with [Antechamber](tools/antechamber.md), check for missing parameters with [parmchk2](tools/parmchk2.md) and build the system with [tleap](tools/tleap.md). Here's my [ParmEd example](tools/parmed.md) for a system with magnesium.
