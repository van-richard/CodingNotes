# Molecular Structure Files

If I email you a picture of a molecule, you can see what it looks like. But what if you want to rotate it? Or measure the distance between two atoms?

Well... you could email me back and ask me to rotate it for you.

Or I can just send you the **coordinates**!! For each atom I need three numbers, `x`, `y` and `z`, to tell you where it is in 3D. The coordinates in these examples are in angstroms (Å). 1 Å is one ten-billionth of a meter.

## Same molecule, different files

Here’s the alanine dipeptide from the [first page](00_overview.md). Click through the tabs and keep an eye on the two red oxygens.

:::::{tab-set}
::::{tab-item} 3D structure

:::{figure} ../../static/images/ala.png
:alt: ChimeraX view of all 22 atoms of alanine dipeptide, with two red oxygens and 12 white hydrogens.
:align: center
:figwidth: 85%

I used the coordinates in [`ala.xyz`](07XYZFiles.md) to make this picture in [ChimeraX](../softwares/chimerax/chimera.md). Carbon is teal, nitrogen is blue, oxygen is red and hydrogen is white. Can you find all 12 hydrogens??
:::
::::
::::{tab-item} PDB file

Here's how I'd write just those two atoms in the PDB format, with residue names and numbers added.

```text
ATOM      8  O   ALA A   2       0.274  -0.568   0.480  1.00  0.00           O
HETATM    9  O   ACE A   1      -3.705   1.850  -0.894  1.00  0.00           O
```

The first oxygen belongs to alanine (`ALA`), and the second belongs to the acetyl group (`ACE`). The three coordinates are rounded to three decimal places. These are example records for our model.
::::
::::{tab-item} XYZ file

Here are the same two lines from [`ala.xyz`](07XYZFiles.md). I left out the header and the other 20 atoms.

```text
O          0.27431       -0.56825        0.48031
O         -3.70495        1.85032       -0.89391
```

Each line gives me the element followed by `x`, `y` and `z`. Can you tell which oxygen belongs to alanine from these two lines alone?
::::
:::::

## What are PDB files?

This gets a little confusing because we use “PDB” to mean two things.

- The **Protein Data Bank** is an archive of structures. If I ask you to “get PDB `1AKI`”, I'm giving you an entry ID you can look up on the [RCSB website](https://www.rcsb.org/).
- **`.pdb`** is a text file format. I can open it with `less` to read the coordinates or with ChimeraX to see the molecule.

Structural biologists use methods such as X-ray crystallography, NMR spectroscopy and cryo-electron microscopy to determine structures. The archive distributes them in **PDBx/mmCIF** (`.cif`) format. Many entries also have a [legacy `.pdb` file](https://www.rcsb.org/docs/general-help/structures-without-legacy-pdb-format-files). We'll look at one on the next page.

## What are XYZ files?

I use `.xyz` files a lot for small molecules in quantum mechanics (QM) calculations. The basic format keeps the elements and their coordinates. If I need to know which residue or chain an atom belongs to, I keep the original structure file too!

**More notes** · [Read a PDB file](06PDBFiles.md) · [Build an XYZ file in IQmol](07XYZFiles.md) · [ChimeraX](../softwares/chimerax/chimera.md)
