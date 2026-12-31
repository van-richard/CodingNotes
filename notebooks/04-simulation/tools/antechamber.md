---
keywords: antechamber, ambertools, bash, GAFF2, MOL2, AM1-BCC
---

# Antechamber

In the [first tutorial](../simple.md) I told `tleap` to make an alanine for me. What if I give it a molecule it's never seen before??

For a small organic molecule, I can use `antechamber` to assign atom types and partial charges. Here's my example for a **neutral** ligand. Start in a separate folder with `ligand.pdb` and save the AmberAssist script below as `antechamber.sh`.

```bash
bash antechamber.sh -r LIG -n 0 ligand.pdb
```

- `-r LIG` sets the residue name in `ligand.mol2`.
- `-n 0` is the **net charge** of the entire molecule. Check the hydrogens and protonation state before you decide what goes here.
- Inside the script, `-at gaff2` selects GAFF2 atom types and `-c bcc` requests AM1-BCC charges.

Open `ligand.mol2` and check the bonds. Do you have the molecule you started with?? Next, [check the parameters with parmchk2](parmchk2.md).

If you came here from the [Claisen tutorial](../claisen.md), keep the GAFF settings in `generate.slurm`. Here I'm using GAFF2 for all three steps, including `parmchk2` and `tleap`.

:::{dropdown} AmberAssist template · `antechamber.sh`

```{amberassist} ambertools/antechamber.sh
:language: bash
:linenos:
```
:::
