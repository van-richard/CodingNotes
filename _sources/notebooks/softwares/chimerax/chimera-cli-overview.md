# ChimeraX Command Line

## Opening PDBs from RCSB

In the **ChimeraX command line**, I type

```text
open 1aki
```

If I type that in Bash, I'm going to be very confused....

That's [lysozyme](https://www.rcsb.org/structure/1AKI) from [Quickstart](../../00-quickstart/06PDBFiles.md). Replace `1aki` with the PDB ID you want from [RCSB](https://www.rcsb.org/).

## Summary of Command Line Options

Say I want to select the alpha carbon of the very first residue in that file.

```text
select #1/A:1@CA
```

| Part | Which one? |
| --- | --- |
| `#1` | Model 1. Check the **Models** panel for the number! |
| `/A` | Chain A |
| `:1` | Residue 1, a lysine here |
| `@CA` | The atom named `CA` |

Wait.... where did I get those numbers?? Look at the second `ATOM` line in [`1AKI.pdb`](../../00-quickstart/06PDBFiles.md). I can read the chain, residue number and atom name right off that line. ChimeraX assigns the **model** number when I open the file.

| What I keep looking for in the menus | What I type |
| --- | --- |
| Select the whole residue | `select #1/A:1` |
| Clear my selection | `select clear` |
| Show the atoms of that residue | `show #1/A:1 atoms` |
| Hide the atoms in the whole model | `hide #1 atoms` |
| Show the ribbon | `show #1 cartoons` |
| Make a molecular surface | `surface #1` |
| Hide that surface | `hide #1 surfaces` |
| Color by element, leaving carbon alone | `color #1 byhetero` |
| Color by chain or model | `color bychain` or `color bymodel` |
| Fit everything visible back in the window | `view` |

:::{dropdown} What about a structure with several chains?

`split #1 chains` separates model `#1` into submodels. Check the Models panel again for the new numbers. If all I want to do is select chain A, `select #1/A` is enough!
:::

**More notes** · [ChimeraX](chimera.md) · [Save a figure](chimera-img-save.md) · [Specifying atoms](https://www.cgl.ucsf.edu/chimerax/docs/user/commands/atomspec.html)
