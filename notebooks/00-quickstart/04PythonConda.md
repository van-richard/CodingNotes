# Python & Conda

:::{note}
I pray to god you did not install Python randomly before reading this.

...if you did, relax. Please don't start uninstalling things either!!
:::

Some open-source programs are written in Python and hosted on GitHub, which is great!.... Until you find out one of them needs a different version of Python.

## Which Python??

**Python** is a programming language. When I type `python myscript.py` in the terminal, I'm asking a program (the Python *interpreter*) to read and run my script. My script might also use code somebody else wrote, e.g., the `matplotlib` package to make a plot.

So when I ask “which Python are you using?”, I'm trying to figure out which interpreter is running your script and which packages it can find.

## Conda

I had multiple versions of Python on my laptop until I was shown **Conda**!

Well... I still have multiple versions of Python on my laptop. At least now I know where they are :-)

Conda lets me create an **environment** for each project. I can pick the version of Python and install the packages I need in that environment.

:::{figure} ../../static/images/quickstart-conda.svg
:width: 100%
:alt: My webdev environment has Python 3.13.1 and Sphinx for these notes. My ambertools23 environment has Python 3.12.7 and AmberTools for simulations.
:align: center

`webdev` and `ambertools23` are names I picked. You won't have these environments just from installing Conda.
:::

<figure class="qs-video">
  <video controls playsinline preload="metadata">
    <source src="../../_static/videos/quickstart-conda.mp4" type="video/mp4">
    <a href="../../_static/videos/quickstart-conda.mp4">Download the video (MP4)</a>
  </video>
  <figcaption>I type <code>python --version</code> twice in the same terminal. Watch the name in parentheses change when I switch environments with <code>conda activate</code>. Then I use <code>conda deactivate</code> to go back.</figcaption>
</figure>

## Where do I get Conda?

I mainly use [Miniforge](https://github.com/conda-forge/miniforge) to install Conda. When you're ready to set it up, here's how I'd pick the installer.

::::{tab-set}
:sync-group: quickstart-os

:::{tab-item} macOS
:sync: macos

On your Mac, check **About This Mac**. For Apple silicon, look for the macOS `arm64` installer. For an Intel Mac, look for macOS `x86_64`.
:::
:::{tab-item} Windows/WSL
:sync: wsl

Open Ubuntu (or your Linux distribution) in Windows Terminal. Run `uname -m` there and choose the **Linux** installer for that architecture. Run it inside WSL. Python installed on the Windows side is separate.
:::
:::{tab-item} Linux
:sync: linux

Open your terminal and use `uname -m` to check the processor architecture. If it prints `x86_64`, for example, pick the Linux `x86_64` installer.
:::
::::

## What about Jupyter?

In **JupyterLab**, I can put my notes, Python code, and plots in one notebook (`.ipynb`) and run one section (*cell*) at a time. The **kernel** runs the code.

Ever install a package and Jupyter still tells you `ModuleNotFoundError`? Check which kernel the notebook is using! Activating another environment in a terminal doesn't switch the kernel of a running notebook.

**More notes** · [Install Miniforge](https://github.com/conda-forge/miniforge#install) · [Create an environment](../03-python/python-conda-env.md) · [JupyterLab & kernels](../03-python/python-conda-jupyter.md)
