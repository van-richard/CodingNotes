---
keywords: tleap, ambertools, bash, 12-6, 12-6-4, GAFF2, ligand, box
---

# tleap

I use `tleap` to make my topology (`.parm7`) and coordinate (`.rst7`) files. If this is your first time, try the short [alanine dipeptide example](../simple.md) first. Here are a few of my AmberAssist templates for when you already have a structure.

Pick **one** tab and save the script with the filename in the example. Several scripts use the same output names, so I keep each system in its own folder.

::::{tab-set}
:::{tab-item} 12-6

For a protein in `system.pdb`, I'm adding a water box and counterions. Check the force fields and the residue names before running this.

```bash
bash tleap.126.sh system.pdb
```

Compare `step3_pbcsetup.pdb` and `step3_pbcsetup_wat.pdb`. Which one has the water box??

```{amberassist} ambertools/tleap/tleap.126.sh
:language: bash
:linenos:
```
:::
:::{tab-item} 12-6-4

Here's my example for a system with magnesium and TIP3P water. This script checks for the parameter file before it starts `tleap`. In my AmberTools environment, I give it the full path.

```bash
ION_FRCMOD="$AMBERHOME/dat/leap/parm/frcmod.ions234lm_1264_tip3p" \
    bash tleap.1264.sh system.pdb
```

Next, [add the C4 coefficients with ParmEd](parmed.md).

```{amberassist} ambertools/tleap/tleap.1264.sh
:language: bash
:linenos:
```
:::
:::{tab-item} Ligand

I already made `ligand.mol2` with [Antechamber](antechamber.md) and `ligand.frcmod` with [parmchk2](parmchk2.md). Here I'm making a library, topology and coordinates for **just the ligand**.

```bash
bash tleap.ligand.sh ligand.mol2
```

```{amberassist} ambertools/tleap/tleap.ligand.sh
:language: bash
:linenos:
```
:::
:::{tab-item} Existing box

What if I already have the water?? I can combine `protein.pdb`, `ion.pdb`, `water.pdb` and the ligand files (`.mol2`, `.frcmod`, `.lib`) and set the box dimensions myself.

```bash
LIGAND=ligand BOX_SIZE="82.0 82.0 82.0" bash tleap.setbox.sh
```

Those lengths in Å are for my example. Use the dimensions of your original box and make sure all the components are still in their original positions.

```{amberassist} ambertools/tleap/tleap.setbox.sh
:language: bash
:linenos:
```
:::
::::

Read the last few lines of `leap.log` and look at the structure before you move on. Did you get the right number of molecules? Did `tleap` add any atoms you weren't expecting?
