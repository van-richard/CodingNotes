# Creating New Environments

You can create a new Conda environment with `conda create` and even pick the version of Python!

Replace `NAME` with your environment name, `VERSION` with the Python version and `PACKAGE` with the package you want to install.

::::{tab-set}
:::{tab-item} New Environment
```bash
conda create -n NAME
```
:::
:::{tab-item} With a specific Python version
```bash
conda create -n NAME python=VERSION
```
:::
::::

## Running the new environment.

```bash
conda activate NAME
```

Now I can install a package. Pick one of these commands.

```bash
conda install PACKAGE
conda install -c conda-forge PACKAGE  # Pick a specific channel with -c
```

## Leaving Environment

Use `deactivate` to leave the current environment.

:::{code} bash
conda deactivate
:::

## Deleting conda environments and related packages.

Deactivate the environment first and double check the name. This removes the whole environment!!

:::{code} bash
conda env remove -n NAME
:::

## List available environments.

```bash
conda env list
```

## List packages within an environment.

```bash
conda activate NAME
conda list
```


## Exporting environments to a YML file.

```bash
conda env export -n NAME > NAME.yml
```


## Installing a Conda environment from a YML file.

On a computer where that environment doesn't already exist, run this from the folder with `NAME.yml`.

```bash
conda env create -f NAME.yml
```

