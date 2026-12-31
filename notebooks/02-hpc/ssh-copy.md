# Transfer Data

## Transferring Files/Folders Remotely

Previously, we learned the Linux commands, `cp` and `mv`, to manage files locally in the `terminal`.

I usually use `rsync` to copy a folder's contents or `scp` (secure copy) for a single file. Here's how I'd use each one to copy files from my laptop to a supercomputer.

::::{tab-set}
:::{tab-item} rsync
```bash
rsync -a /path/to/source/ username@hostname:/path/to/destination/
```
:::
:::{tab-item} scp
```bash
scp /path/to/file username@hostname:/path/to/destination/
```
:::
::::

The `source` (original file) goes first, followed by the `destination` (where you want the copy). Sound familiar? Same order as `cp`!

Let's say I want to copy [`ala.xyz`](../00-quickstart/07XYZFiles.md) from my laptop to my home directory on the supercomputer. On my laptop, in the folder with `ala.xyz`, I'd use one of these. Change `username` to yours.

::::{tab-set}
:sync-group: lab-cluster

:::{tab-item} OSCER/Sooner
:sync: sooner

```bash
scp ala.xyz username@sooner.oscer.ou.edu:
```
:::
:::{tab-item} Pete
:sync: pete

```bash
scp ala.xyz username@pete.hpc.okstate.edu:
```
:::
:::{tab-item} Brandeis HPCC
:sync: brandeis

```bash
scp ala.xyz username@hpcc.brandeis.edu:
```
:::
::::

**Don't forget the `:`** at the end!! Leaving the path after it blank puts the file in your remote home directory. To copy it back, switch the source and destination. Watch out for files with the same name.

I recommend using `rsync` for folders you copy over and over again. By default, it skips files if the size and modification time match.

## Command Execution with `ssh`

What if the only thing I want to do is check if the file made it there? I can add a command to the end of my [usual login command](ssh-login.md).

::::{tab-set}
:sync-group: lab-cluster

:::{tab-item} OSCER/Sooner
:sync: sooner

```bash
ssh username@sooner.oscer.ou.edu ls -l ala.xyz
```
:::
:::{tab-item} Pete
:sync: pete

```bash
ssh username@pete.hpc.okstate.edu ls -l ala.xyz
```
:::
:::{tab-item} Brandeis HPCC
:sync: brandeis

```bash
ssh username@hpcc.brandeis.edu ls -l ala.xyz
```
:::
::::

I still have to authenticate. Once `ls` is done, I'm back at the prompt on my laptop.
