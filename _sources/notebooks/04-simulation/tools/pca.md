---
keywords: principal, component, analysis, pca, dimension, reduction, dimensional, variance, pc1, pc2
---

# Principal Component Analysis

I have 500 structures of alanine dipeptide. Can I put them all on **one plot** and see which ones look similar?

Principal component analysis (PCA) gives me a set of directions along which the coordinates vary. After fitting the structures, I can project each one onto the first two of those directions (PC1 and PC2). Here, each dot is a frame and the color tells me when I saw it.

## Try it with alanine dipeptide

From the [simple](../simple.md) folder, load just the non-hydrogen atoms of the peptide. PyTraj fits the structures to the average before calculating the principal components.

```python
import matplotlib.pyplot as plt
import numpy as np
import pytraj as pt

traj = pt.load("prod.nc", "step3_pbcsetup.parm7", mask=":1-3&!@H=")
projection, modes = pt.pca(traj, mask=":1-3", n_vecs=2)
pc1, pc2 = projection
plt.scatter(pc1, pc2, c=np.arange(1, traj.n_frames + 1), s=12)
plt.colorbar(label="Frame")
plt.xlabel("PC1 (Å)")
plt.ylabel("PC2 (Å)")
plt.savefig("pca.png", bbox_inches="tight")
```

Do the first few frames end up near the last few? Two points can overlap in this projection and still differ along another component. If you're curious, compare those frames in the [pairwise RMSD plot](2drmsd.md).

## My AmberAssist templates

:::{dropdown} Example with PyTraj

Change the topology, trajectory and atom mask. If you calculate percentages by dividing by the sum of the eigenvalues you kept, you're measuring a fraction of **those modes**. You'll need the total variance to report a fraction of all the motion.

```{amberassist} ambertools/pytraj/pca.py
:language: python
:linenos:
```
:::

:::{dropdown} PCA with histograms

Here I want to compare several systems on the **same axes**. I select corresponding atoms in the same order, combine the trajectories and do one PCA. Check `dnames`, the masks and the number of files skipped by `[n_cords:]`. If your systems have different frame counts, check that the list of files going into the combined trajectory includes each system.

```{amberassist} ambertools/pytraj/pca-hist.py
:language: python
:linenos:
```
:::

:::{dropdown} Example with CPPTRAJ

I use the first script for one system and the second to compare two. Change the module, directories and mask for your system. Open `step3-mode1.nc` with `step3-mode.parm7` to see what motion PC1 describes. The frames in that file illustrate motion along the mode, so don't read them as a timeline of the simulation!

```{amberassist} ambertools/cpptraj/cpptraj.pca1.sh
:language: bash
:linenos:
```

```{amberassist} ambertools/cpptraj/cpptraj.pca2.sh
:language: bash
:linenos:
```
:::
