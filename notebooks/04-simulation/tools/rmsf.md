---
keywords: root, mean, square, fluctuation, rmsf, pytraj
---

# Root Mean Square Fluctuation (RMSF)

Which of those two oxygens moved around more??

With [RMSD](rmsd.md) I got one number per frame. Here I want one number per **atom**. I'll line up the structures first and look at how much each atom fluctuates around its own average position.

Try this in the [simple](../simple.md) folder. I'll keep just the peptide when I load the trajectory and fit the non-hydrogen atoms to the first frame.

```python
import pytraj as pt

traj = pt.load("prod.nc", "step3_pbcsetup.parm7", mask=":1-3")
pt.superpose(traj, ref=0, mask="!@H=")
for atom, rmsf in pt.rmsf(traj, mask=":1-2@O"):
    print(f"Atom {int(atom)}   {rmsf:.2f} Å")
```

Here's what I got with my reference files.

```text
Atom 6   0.80 Å
Atom 16   0.90 Å
```

The oxygen on alanine (16) fluctuated a little more than the one on the acetyl group (6) in this trajectory. Try changing the **fit** to `:2@N,CA,C`. Did you get the same answer?

:::{dropdown} My AmberAssist template for a protein

Change `pname` and `tname` to match your files. With one alpha carbon per residue, I can plot RMSF along the protein. Check the residue numbering against your topology. To use the value of `figname` in the filename, use `plt.savefig(f'img/{figname}.png', dpi=300)`.

```{amberassist} ambertools/pytraj/rmsf.py
:language: python
:linenos:
```
:::
