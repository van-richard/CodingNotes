# Create AutoDock Vina Conda Environment on HPC

Here's how I set up [AutoDock Vina](https://autodock-vina.readthedocs.io/en/latest/installation.html) on Pete.

First, [log in to Pete](../02-hpc/ssh-login.md) with your own username.

```bash
ssh username@pete.hpc.okstate.edu
```

Start an interactive session following Pete's instructions. I'm assuming I already have [Conda](python-conda.md) available there.

I create an environment named `vina` with Python 3.10, **activate it** and then install [Vina from conda-forge](https://anaconda.org/conda-forge/vina).

```bash
conda create -n vina python=3.10
conda activate vina
conda install -c conda-forge vina
```

Did I install the command line program and the Python package?? I check both.

```bash
vina --help
python -c "import vina; print(vina.__file__)"
```

If I'm also using [Jupyter](python-conda-jupyter.md), I like to have these packages in the same environment.

```bash
conda install -c conda-forge nb_conda_kernels matplotlib pandas
```

## What about ADFR Suite?

That's a separate install. I download the **Linux 64 tarball installer** for [ADFR Suite 1.0](https://ccsb.scripps.edu/adfr/downloads/) and [copy it to Pete](../02-hpc/ssh-copy.md).

From the folder with the tarball, here's my example using [Scripps' Linux instructions](https://ccsb.scripps.edu/adcp/windows10/). Pick a new installation folder if you already have `~/Programs/ADFR10`.

```bash
mkdir -p "$HOME/Programs"
tar -xzf ADFRsuite_x86_64Linux_1.0.tar.gz
cd ADFRsuite_x86_64Linux_1.0
bash ./install.sh -d "$HOME/Programs/ADFR10" -c 0
```

Once the installation finishes, I add the `bin` folder to my `PATH` for this session.

```bash
export PATH="$HOME/Programs/ADFR10/bin:$PATH"
command -v adfr
```

If that works, I can put the `export` line in my [Bash startup file](../01-commandline/bash/bash-startup.md).
