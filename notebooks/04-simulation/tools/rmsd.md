---
keywords: root, mean, square, deviation, rmsd, pytraj
---

# Root Mean Square Deviation (RMSD)

How different is the last structure in my trajectory from the first one?

Well.... I could rotate the entire molecule and all of the coordinates would change!! So first I superimpose the two structures. The Root Mean Square Deviation (RMSD) tells me how far apart the corresponding atoms are after the fit.

$$
\mathrm{RMSD} = \sqrt{\frac{1}{N} \sum_{i=1}^{N} \|\mathbf{v}_i - \mathbf{w}_i\|^2}
$$

Here $N$ is the number of atoms I selected. $\mathbf{v}_i$ and $\mathbf{w}_i$ are the coordinates of atom $i$ in the two structures.

:::{dropdown} Written out with xyz-coordinates

$$
\mathrm{RMSD} = \sqrt{\frac{1}{N} \sum_{i=1}^N
      ((v_{ix} - w_{ix})^2 + (v_{iy} - w_{iy})^2 + (v_{iz} - w_{iz})^2)}
$$
:::

## Which atoms do I use?

For proteins, you'll see people use `@CA` to select the alpha carbons. Try counting how many alpha carbons we have in [alanine dipeptide](../simple.md).... **one**. I could fit that one atom perfectly in every frame!

From the `simple` folder, let's use PyTraj to select the three residues (`:1-3`) and leave out the hydrogens (`!@H=`). The `&` means both conditions have to be true.

```python
import matplotlib.pyplot as plt
import numpy as np
import pytraj as pt

traj = pt.iterload("prod.nc", "step3_pbcsetup.parm7")
rmsd = pt.rmsd(traj, mask=":1-3&!@H=", ref=0)
time_ps = np.arange(1, len(rmsd) + 1) * 0.2

print(rmsd[0], rmsd[-1])
plt.plot(time_ps, rmsd)
plt.xlabel("Production time (ps)")
plt.ylabel("RMSD (Å)")
plt.savefig("rmsd.png", bbox_inches="tight")
```

`ref=0` is the first saved frame, so the first RMSD should be very close to zero. I saved one frame every 0.2 ps (`ntwx` × `dt`). If you changed either of those in `prod.mdin`, change the spacing on the plot too!

You'll see RMSD used to judge convergence in just about every MD paper. Two very different structures can have the same RMSD to the first frame. A flat line alone doesn't tell me I've sampled everything. Try comparing [every frame to every other frame](2drmsd.md).

:::{dropdown} My AmberAssist template for a protein

Check the order of `prod*.nc` and the time units. `np.arange(len(_data))` gives me frame indices. If your copy says `exist=ok=True`, fix that typo before you run it! The line should read `os.makedirs('data', exist_ok=True)`.

```{amberassist} ambertools/pytraj/rmsd.py
:language: python
:linenos:
```
:::
