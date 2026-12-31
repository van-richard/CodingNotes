# Tutorial

## Do I need a supercomputer for this??

For the first two tutorials? Nope!! I use AmberTools on my laptop. For the last one I'll show you how I set up the jobs on Pete.

| What we'll do | What you'll have at the end |
| --- | --- |
| 1. [Put alanine dipeptide in water](simple.md) | One trajectory (`prod.nc`) and a distance for each frame (`oo.dat`) |
| 2. [Put **two** of them in water](distance.md) | Four runs. Compare the distance I asked for with the one I actually got. |
| 3. [Model a chemical reaction](claisen.md) | 21 umbrella windows. Check for overlap between neighboring windows before interpreting the free energy profile. |

If you already have a trajectory, you can skip ahead to [Analysis](analysis.md).

(ambertools-setup)=
## Before we start

I'm assuming you've already [installed Conda](../00-quickstart/04PythonConda.md). Open your terminal and let's see which [environments](../03-python/python-conda-env.md) you have.

```bash
conda env list
```

::::{tab-set}
:::{tab-item} I need AmberTools

You only have to create this environment once.

```bash
conda create -n ambertools -c conda-forge ambertools
conda activate ambertools
```
:::
:::{tab-item} I already have it

```bash
conda activate ambertools
```

Use the name from **your** list. I called one of mine `ambertools23`.
:::
::::

```bash
command -v tleap
command -v sander
command -v cpptraj
```

I want to see **three paths**. I'll use `tleap` to build my system, `sander` to run the simulation and `cpptraj` to look at the results. If you open a new terminal, remember to activate your environment again!!

## Where do I put all these files?

My first two simulations both have a file called `step3_pbcsetup.parm7`. One describes **one** alanine dipeptide in water. The other describes **two**. Guess what happens if I save them in the same folder....

```text
~/Tutorials/
├── simple/          ← my first simulation
├── distance/        ← my second simulation
└── references/      ← the files I downloaded
    ├── simple/
    ├── distance/
    └── claisen/
```

You can make the folders as you go. On Pete I'll use a separate `claisen/pm3/` folder in scratch.

:::::{dropdown} I just want to try the analysis. Can I use your files?

Yes!! Download {download}`simple.tar.xz <../../_drafts/tar/simple.tar.xz>`, {download}`distance.tar.xz <../../_drafts/tar/distance.tar.xz>` or {download}`claisen.tar.xz <../../_drafts/tar/claisen.tar.xz>`. These are my original runs. I'll point out where the filenames and settings differ as we go.

Here's how I'd unpack the first one if my browser saved it in Downloads.

```bash
mkdir -p ~/Tutorials/references
cd ~/Tutorials/references
```

::::{tab-set}
:sync-group: quickstart-os

:::{tab-item} macOS
:sync: macos

```bash
tar -xJf ~/Downloads/simple.tar.xz
```
:::
:::{tab-item} Windows/WSL
:sync: wsl

In Ubuntu, replace `van` with your Windows user folder name.

```bash
tar -xJf "/mnt/c/Users/van/Downloads/simple.tar.xz"
```
:::
:::{tab-item} Linux
:sync: linux

```bash
tar -xJf ~/Downloads/simple.tar.xz
```
:::
::::

```bash
cd simple
ls step3_pbcsetup.parm7 prod.nc
```

If you see both files, go straight to {ref}`measuring the two oxygens <measure-oxygens>`. Stay in this folder so the topology and trajectory come from the same run.
:::::

Ready? Let's [make one molecule](simple.md).
