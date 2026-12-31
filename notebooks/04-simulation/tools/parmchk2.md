---
keywords: parmchk2, ambertools, GAFF, GAFF2, frcmod
---

# parmchk2

I have a [MOL2 file](antechamber.md) with atom types and charges. Does my force field have parameters for all the bonds, angles and torsions in this molecule?

`parmchk2` looks for missing parameters and tries to fill in the gaps using similar atom types. For the GAFF2 example, I run this in the folder containing `ligand.mol2`.

```bash
parmchk2 -i ligand.mol2 -f mol2 -s gaff2 -o ligand.frcmod
cat ligand.frcmod
```

An empty section can be perfectly fine! The parameters may already be in the force field. Check any estimates and lines marked `ATTN` or `need revision` before you load the file in [tleap](tleap.md).

:::{dropdown} AmberAssist template · `parmchk2.sh`

Check the `-s` option in your copy of the script. In AmberTools 23, leaving it out selects GAFF. If you used GAFF2, use the command above. The script skips an existing `.frcmod`, so check which file you're looking at if you changed the ligand.

```{amberassist} ambertools/parmchk2.sh
:language: bash
:linenos:
```
:::
