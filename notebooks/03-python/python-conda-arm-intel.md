---
keyword: macOS, m1, m2, arm, intel, conda, environment, CONDA_SUBDIR, osx-64
---

# Intel Environments on M1/M2

If you have a MacBook with an M1 or M2 chip, you might have found out some Python libraries are only available for Intel Macs.

One workaround is to make an Intel Conda environment and run it with Rosetta!

**My example with AmberTools on an M2 MacBook**

- Create an environment named `ambertools23` and activate it.

```bash
CONDA_SUBDIR=osx-64 conda create -n ambertools23 python=3.10
conda activate ambertools23
```

- Check which Python I'm running. I should get `x86_64`.

```bash
python -c "import platform; print(platform.machine())"
```

- Tell Conda to keep using Intel packages in this environment.

```bash
conda env config vars set CONDA_SUBDIR=osx-64
```

- Deactivate and reactivate the same environment for the change to take effect.

```bash
conda deactivate
conda activate ambertools23
```

- Install AmberTools! The environment name alone doesn't pick the package version.

```bash
conda install -c conda-forge ambertools
```
