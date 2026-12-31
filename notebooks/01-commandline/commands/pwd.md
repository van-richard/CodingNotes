# pwd

:::{index} ! current directory
:::

## Where am I? Print the current directory

If somebody tells you to “run this in your project folder”, first check which folder you're in!

```bash
pwd
```

`pwd` stands for *print working directory*. For example, if I see `/home/van/Tutorials/simple`, then `less job.slurm` looks for `job.slurm` in that folder.

Same path in two different terminals? If I logged into a supercomputer in one of them, I also check `hostname`. Two computers can have folders with the same name.

**More notes** · [Commands](toc.md) · [Change folders](cd.md) · [List files](ls.md) · [Remote login](ssh.md)
