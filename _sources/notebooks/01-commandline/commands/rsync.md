---
keywords: download, upload, file, folder, file management, sync, rsync
---

# rsync

:::{index} ! upload folder, ! download folder
:::

## Upload a folder to a supercomputer

I usually use `scp` to send a single file. If I'm copying the same folder over and over again, I'd rather skip the files that haven't changed!

I'm using Brandeis HPCC. Change `username` to yours and use [your cluster's address](../../02-hpc/ssh-login.md). If you set up [SSH shortcuts](../../02-hpc/ssh-config.md), you can shorten `username@hpcc.brandeis.edu` to `hpcc`.

From my **laptop**, I preview the changes with a dry run (`-n`).

```bash
rsync -avni inputs/ username@hpcc.brandeis.edu:inputs/
```

If the list looks right, I remove the `n` and run `rsync -avi inputs/ username@hpcc.brandeis.edu:inputs/`. This can overwrite files at the destination.

## Download results to my laptop

Now I put the remote folder first. I want a copy of the results in `runs/` on the cluster. I'm still typing on my laptop!

```bash
rsync -avni username@hpcc.brandeis.edu:runs/ runs/
```

Again, this is a preview. Drop the `n` when you're ready to copy.

## Why did I get a folder inside a folder??

Say I have `inputs/ala.xyz` and an empty folder called `backup` on my laptop.

| Source and destination | Where `ala.xyz` ends up |
| --- | --- |
| `inputs/ backup/` | `backup/ala.xyz` |
| `inputs backup/` | `backup/inputs/ala.xyz` |

The trailing slash on the **source** tells `rsync` to copy the *contents* of that folder.

:::{dropdown} What do the options mean?

| Option | Meaning |
| --- | --- |
| `-a` | Archive mode. Copy recursively and preserve attributes such as modification times |
| `-v` | Verbose output |
| `-n` | Dry run. Preview the transfer |
| `-i` | Itemize changes for each file |
| `-u` | Skip files that are newer at the destination |
| `-m` | Prune empty directories from the transfer list |

By default, `rsync` compares file sizes and modification times to decide what to skip. The commands above leave extra files at the destination alone.
:::

**More notes** · [Commands](toc.md) · [Copy one file](scp.md) · [Transfer files](../../02-hpc/ssh-copy.md)
