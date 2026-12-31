# Find and load a module

<span id="module-compilers-softwares"></span>

I'm on the supercomputer. Someone tells me to load GCC 12.2. First thing I do is check whether they even have it....

```bash
module list
module avail gcc
```

`module list` shows what I've **already loaded**. `module avail gcc` shows me the matching modules I can load in my current environment. Leave off `gcc` to see the whole list. Good luck scrolling through that one!!

I'm using [Lmod](https://lmod.readthedocs.io/en/latest/010_user.html) for these examples. Follow your center's instructions for where to use `module`. Save the calculations for a compute node.

## Uses of `module`

Suppose I see `gcc/12.2` in the list. Use the **exact name** from your cluster, including capitalization and the version number.

::::{tab-set}
:::{tab-item} Before

```bash
command -v gcc
```

```text
/usr/bin/gcc
```

That's the copy I started with in [my example](module.md). If you don't have a default `gcc`, you might get nothing here.
:::
:::{tab-item} Load

```bash
module load gcc/12.2
module list
command -v gcc
gcc --version
```

Now I see `gcc/12.2` in my list of loaded modules and `/apps/gcc/12.2/bin/gcc` for the path. Check the first line of the version information too!
:::
:::{tab-item} Unload

```bash
module unload gcc/12.2
module list
command -v gcc
```

In this example I'm back to `/usr/bin/gcc`. I didn't uninstall anything!
:::
::::

## I can't find the module

On some clusters I'll only see a program in `module avail` after I've loaded the compiler used to build it. How am I supposed to know which compiler that was??

```bash
module spider gcc
module spider gcc/12.2
```

Lmod's `spider` searches across the module hierarchy. Use the first command to find versions, then ask about a specific version to see any prerequisites. If Lmod lists several combinations of modules, pick **one** combination.

:::{dropdown} A few more commands I keep forgetting

| What I want to do | What I type in Lmod |
| --- | --- |
| Read the instructions for a module | `module help gcc/12.2` |
| See which paths and variables it changes | `module show gcc/12.2` |
| Ask Lmod to unload everything | `module purge` |
| Go back to the system defaults | `module reset` |
| Load my saved default collection, or the system defaults if I haven't saved one | `module restore` |
| Look up the options | `module help` or `man module` |

Lmod may reload some modules after `module purge`. These are called *sticky* modules. Check `module list` before and after. I wouldn't put a `purge` at the top of every script without first checking what my center loads for me!
:::

## Where does this go in my Slurm script?

If my job needs that version of GCC, I put these lines **after** the last `#SBATCH` directive and **before** the command that needs the compiler.

```bash
module load gcc/12.2 || exit 1
module list
gcc --version
```

The `|| exit 1` stops my script if the module fails to load. I'd like to find that out *before* I spend two days running something with the wrong version....

I keep the list and version information in my job logs. Later on when someone asks me what I used, I can pretend I remember :-)

**More notes** · [Software modules](module.md) · [Slurm scripts](slurm.md) · [Quick command reference](../01-commandline/commands/module.md)
