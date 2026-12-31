# quickstart

## wait.... do I need to download ALL of these??

no.

I joined a computational lab with no prior experience in coding. If you had told me to go download a `PDB`, I probably would've Googled “how to install PDB”.

Anyways... let's say I'm looking at a small molecule called alanine dipeptide. How far apart are the two oxygen atoms? Does that distance change when the molecule moves around in water?

:::{figure} ../../static/images/quickstart-project.svg
:width: 100%
:alt: Start with a molecular structure, simulate its motion in water, then plot how the distance between two oxygens changes.
:align: center

Same molecule, three different things I can do with it. I used ChimeraX for both snapshots. See those little white balls? Those are the hydrogens. We'll come back to those two red oxygens [at the end](08BasicMD.md).
:::

**If you're new here**, skim through these notes first. You can follow along without installing anything or having a supercomputer account!!

| When someone in the lab says... | Start here |
| --- | --- |
| “Open a terminal and go to that folder” | [Terminal](01terminal.md) and [text editors](02vim.md) |
| “I submitted a job” | [Supercomputers](03Supercomputer.md) |
| “Which Python are you using?” | [Python & Conda](04PythonConda.md) |
| “Can you send me the structure?” | [Structure files](05StructureFiles.md), [PDB](06PDBFiles.md) and [XYZ](07XYZFiles.md) |
| “Let's look at the trajectory” | [Molecular dynamics](08BasicMD.md) |

## Suggested Softwares

Depending on your project, you might only use a few of these. Click the tabs to see what each program does.

::::{tab-set}
:::{tab-item} Structures

| Tool | What I use it for |
| --- | --- |
| [RCSB Protein Data Bank](https://www.rcsb.org/) | Find and download structures. It's a website! |
| [ChimeraX](https://www.cgl.ucsf.edu/chimerax/) | Open a protein and see what's around a particular residue. |
| [IQmol](https://iqmol.org/) | Draw a small molecule in 3D and save its coordinates. |
| [VMD](https://www.ks.uiuc.edu/Research/vmd/) | Play back a simulation and measure how things move. |
| [Chimera](https://www.cgl.ucsf.edu/chimera/) | View and edit structures with the older UCSF program. |
| [PyMOL](https://pymol.org/edu/) | Make figures of molecular structures. |
:::
:::{tab-item} Coding & writing

| Tool | What I use it for |
| --- | --- |
| [Miniforge](https://github.com/conda-forge/miniforge) | Get Conda to manage Python environments. |
| [JupyterLab](https://jupyter.org/) | Run code a little at a time and keep my notes and plots together. |
| [Google Colab](https://colab.research.google.com/) | Try a Python notebook in a browser. |
| [GitHub](https://github.com/) | Share code and keep track of changes (including these notes). |
| [Overleaf](https://www.overleaf.com/) | Write papers together in LaTeX. |
:::
:::{tab-item} Small molecules

| Tool | What I use it for |
| --- | --- |
| [ChemDraw](https://connect.revvitysignals.com/sitesubscription/) | Draw chemical structures and reaction schemes in 2D. |
| [AutoDock Tools](https://ccsb.scripps.edu/mgltools/) | Prepare input files for docking. |
| [AutoDock Vina](https://vina.scripps.edu/downloads/) | Try different ways a small molecule can fit into a binding site. |
| [Schrödinger Maestro](https://www.schrodinger.com/platform/products/maestro/) | Prepare and visualize molecules in the Schrödinger software suite. |
:::
::::

If you're unsure what to install, ask the person you're working with. Saves you from downloading five different programs just to open one file...

**More notes** · [Command reference](../01-commandline/commands/toc.md) · [HPC](../02-hpc/toc.md) · [Python](../03-python/toc.md) · [First MD simulation](../04-simulation/simple.md)
