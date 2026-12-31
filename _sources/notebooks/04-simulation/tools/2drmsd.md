---
keywords: 2drmsd, 2D, pytraj, pairwise, distance, matrix.dist, heatmap, matrix, interaction
---

# Pairwise RMSD

Remember the two structures I picked out in [Quickstart](../../00-quickstart/08BasicMD.md)? The oxygens were farthest apart at 34 ps and closest at 64 ps. How different were the **structures**?

Instead of always using the first frame as my [RMSD](rmsd.md) reference, I can compare each frame to every other frame. For my 500 frames, I end up with a 500 × 500 matrix.

:::{figure} ../../../static/images/simulation-pairwise.png
:width: 100%
:align: center
:alt: Symmetric pairwise RMSD heatmap of 500 alanine dipeptide frames. The diagonal is zero. Frames 170 and 320 have a heavy-atom RMSD of 1.30 angstroms.

Follow frame **170** up and frame **320** across. I get **1.30 Å** after fitting the 10 non-hydrogen atoms in alanine dipeptide. Swapping the two frames gives the same answer. See why the plot looks like a mirror image across the diagonal??
:::

Try it with my [simple](../simple.md) files. I saved a frame every 0.2 ps. Python starts counting at 0, so frame 170 is at index 169.

```python
import matplotlib.pyplot as plt
import pytraj as pt

traj = pt.iterload("prod.nc", "step3_pbcsetup.parm7")
data = pt.pairwise_rmsd(traj, mask=":1-3&!@H=")
print(data.shape)
print(data[319, 169])  # row 320, column 170

n = len(data)
plt.imshow(data, origin="lower", extent=(0.5, n + 0.5, 0.5, n + 0.5))
plt.colorbar(label="RMSD (Å)")
plt.xlabel("Frame")
plt.ylabel("Frame")
plt.savefig("pairwise.png", bbox_inches="tight")
```

What do you expect for `data[169, 169]`? You're comparing a structure to itself!

:::{dropdown} My AmberAssist template for a protein

Change both paths in `pt.iterload`, check the `@CA` selection and uncomment `plt.savefig` to keep the figure. Try a short trajectory first. Twice as many frames means four times as many entries in the matrix.

```{amberassist} ambertools/pytraj/rmsd-pairwise.py
:language: python
:linenos:
```
:::
