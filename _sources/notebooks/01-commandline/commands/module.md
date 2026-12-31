# module

## Find and load software on a supercomputer

I know the cluster has the program installed.... so why am I getting `command not found`?

On a compute node that uses environment modules, I'd check what's available and what's already loaded.

```bash
module avail
module list
```

Say I see `gcc/12.2` in the list of available modules. Here's how I'd load that version, check it and unload it again. Use a name from **your** cluster!

```bash
module load gcc/12.2
gcc --version
module unload gcc/12.2
```

Loading a module changes my shell environment. If a job needs that program, I put the `module load` line in my job script too.

If you see `module purge` in a script, it requests that the module system unload all the loaded modules. Check `module list` afterwards.

**More notes** · [Commands](toc.md) · [Module examples](../../02-hpc/module-overview.md) · [Submit a job](sbatch.md)
