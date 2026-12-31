# mv

:::{index} ! rename file, ! move file
:::

## Rename a file

Where's the rename command?? It's `mv`.

Say I made a new copy of `job.slurm` and called it `job-copy.slurm`. I want to give it a more helpful name.

```bash
mv -i job-copy.slurm production.slurm
```

Same folder, different name. I still have `job.slurm` and my copy is now called `production.slurm`.

## Move files and folders

I can also move the file into an existing folder, or rename the whole folder.

```bash
mv -i production.slurm inputs/
mv -i inputs old-inputs
```

Here I'm assuming `old-inputs` doesn't exist yet. If it's already a folder, `inputs` goes inside it.

`-i` asks before overwriting a file. And for folders, **you don't need `-r` with `mv`!!**

**More notes** · [Commands](toc.md) · [Keep a copy](cp.md) · [Make a folder](mkdir.md)
