# Software modules

<span id="module-compilers-softwares"></span>

## wait.... didn't you say this was already installed??

Yup! So why am I getting `command not found`? Or even better.... why am I getting a completely different version from the one you're using??

Let's say the computing center has three versions of GCC installed. GCC is a collection of compilers. When I type `gcc`, how does [Bash](../01-commandline/bash/bash-startup.md) know which one I want?

```bash
command -v gcc
gcc --version
```

The first command tells me where Bash found `gcc`. The second tells me which version I'm using.

## What did I just load?

On a lot of clusters I can pick the version I want using `module`. A *modulefile* contains instructions for changing my shell environment. One of the things it can change is `PATH`, the list of folders Bash looks through to find a program.

:::{figure} ../../static/images/hpc-module.svg
:width: 100%
:alt: Before loading the module, Bash finds gcc in /usr/bin. Loading gcc/12.2 puts /apps/gcc/12.2/bin first in PATH, so Bash finds that copy of gcc instead.

Both copies were there the entire time!! All I did here was change which folder Bash checks first. The paths and version numbers are examples.
:::

A module can also set variables that tell a compiler where to find libraries and header files. If you're curious, `module show gcc/12.2` shows what that particular module would change.

Do I need to load anything for the [job that finds the oxygens](slurm.md) in `ala.xyz`? On a typical Linux cluster, `hostname`, `pwd` and `grep` are already available. I'd save myself the typing :-)

:::{note}
Somehow, I seem to have created my own modulefiles for the computers I use. You can find them in [PL888](https://github.com/van-richard/PL888). You don't need them to follow along here.
:::

**More notes** · [Find and load a module](module-overview.md) · [My Bash configuration](../01-commandline/bash/bash-startup.md) · [Slurm scripts](slurm.md)
