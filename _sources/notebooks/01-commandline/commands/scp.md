---
keywords: download, upload, file, folder, file management, sync
---

# scp

:::{index} ! upload file, ! download file
:::

## Upload a file to a supercomputer

I downloaded [`ala.xyz`](../../00-quickstart/07XYZFiles.md) to my laptop. How do I get it onto the cluster?

Open a terminal **on your laptop** in the folder with `ala.xyz`. I'm using Brandeis HPCC here. Replace `username` with yours. For Sooner or Pete, use [your cluster's address](../../02-hpc/ssh-login.md).

```bash
scp ala.xyz username@hpcc.brandeis.edu:
```

Same order as `cp`. The source goes first, then the destination. **Don't forget the `:`** after the hostname!! An empty path after it means my home directory on the cluster.

## Download a file to my laptop

I still run this command on my laptop. This time I put the remote file first.

```bash
scp username@hpcc.brandeis.edu:ala.xyz ala-from-cluster.xyz
```

I gave the copy a new name so I don't overwrite the original.

## Copy a folder

With [my SSH shortcuts](../../02-hpc/ssh-config.md), I can replace `username@hpcc.brandeis.edu` with `hpcc`.

| What I want | What I type on my laptop |
| --- | --- |
| Upload my `inputs` directory | `scp -r inputs hpcc:` |
| Download my `results` directory | `scp -r hpcc:results .` |

`-r` copies the directory and its contents. The `.` at the end means *here*.

**More notes** · [Commands](toc.md) · [Transfer examples for all three clusters](../../02-hpc/ssh-copy.md) · [Sync folders](rsync.md)
