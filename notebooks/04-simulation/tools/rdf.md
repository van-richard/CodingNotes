---
keywords: radial, distribution, function, rdf, pytraj, python
---

# Radial Distribution Function (RDF)

How close does a water molecule get to the oxygen on alanine?

I could measure the distance to one water molecule, but what happens when that water leaves and another one takes its place?? Let's use **all** of the water oxygens in [our simulation](../simple.md).

The radial distribution function, $g(r)$, compares the density of water oxygens in a thin shell at distance $r$ to their average density in the box. At $g(r)=1$ the two densities are the same.

```python
import matplotlib.pyplot as plt
import pytraj as pt

traj = pt.iterload("prod.nc", "step3_pbcsetup.parm7")
r, g = pt.rdf(traj, solute_mask=":2@O", solvent_mask=":WAT@O",
              bin_spacing=0.1, maximum=10.0, volume=True)
plt.plot(r, g)
plt.axhline(1, linestyle="--", color="gray")
plt.xlabel("O–O distance (Å)")
plt.ylabel("g(r)")
plt.savefig("rdf.png", bbox_inches="tight")
```

In my trajectory there's a peak around **2.8 Å**. What happens if you change `:2@O` to `:1@O`? Keep the original trajectory for this one. If you [stripped the water](cpptraj-dry.md), you just got rid of all the atoms I wanted to measure!

:::{dropdown} My example with two magnesium ions

Here I'm looking for sodium ions around each magnesium. Change the filenames, Mg residue numbers and sodium residue name to match your own system. I use `volume=True` so the density used for normalization comes from the simulation box.

```python
from glob import glob
import matplotlib.pyplot as plt
import pytraj as pt

mgs = [1358, 1360]  # MgA, MgB
traj = pt.iterload(sorted(glob("../1leader/4ntds/prod0?.nc")),
                   "../1leader/4ntds/step3_pbcsetup_1264.parm7")

fig, axes = plt.subplots(2, sharex=True)
for mg, ax in zip(mgs, axes):
    r, g = pt.rdf(traj, solute_mask=f":{mg}", solvent_mask=":Na+",
                  bin_spacing=0.2, maximum=12.0, volume=True)
    ax.plot(r, g, label=f"Mg residue {mg}")
    ax.set_ylabel("g(r)")
    ax.legend()

axes[-1].set_xlabel("Mg–Na distance (Å)")
fig.savefig("rdf-mg.png", bbox_inches="tight")
```
:::
