# mkdir

:::{index} ! make folder
:::

## Make a new directory

I want a project folder called `simple`, inside a `Tutorials` folder, inside my home directory.

```bash
mkdir -p ~/Tutorials/simple
cd ~/Tutorials/simple
pwd
```

`mkdir` makes a folder. `cd` takes me into it. I still have to do the second part!!

The `-p` option creates the parent directories along the way if they're missing. If `simple` already exists, `-p` leaves its contents alone.

To make two folders right here, I can give `mkdir` both names at once.

```bash
mkdir inputs results
```

**More notes** · [Commands](toc.md) · [Change folders](cd.md) · [Create files](touch.md) · [Loops](../bash/bash-loops.md)
