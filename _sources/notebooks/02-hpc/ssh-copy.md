# Transfer Data

## Transferring Files/Folders Remotely

Remember [`cp`](../01-commandline/commands/cp.md)? The original file (source) goes first, followed by the destination (where I want the copy). Same order with [`scp`](../01-commandline/commands/scp.md) and [`rsync`](../01-commandline/commands/rsync.md)!

:::{figure} ../../static/images/hpc-transfer.svg
:width: 100%
:alt: Upload ala.xyz and job.slurm from my laptop to my_project on the cluster. After the job finishes, download 12345.out to my laptop as ala-12345.out.

I type **both** commands on my laptop. The `:` goes after the name of the remote computer. Watch which side it's on when I copy the results back!!
:::

## Upload the two files

Here's the {download}`ala.xyz <../../static/quickstart/ala.xyz>` file from Quickstart and the five-minute {download}`job.slurm <../../static/commandline/job.slurm>` script we edited in [Vim](../01-commandline/vim/vi.md).

On **your laptop**, open a [terminal in the folder with both files](../01-commandline/toc.md). If you're already logged into the cluster, open another local tab. Check the filenames first.

```bash
pwd
ls -l ala.xyz job.slurm
```

I'm using [my SSH shortcuts](ssh-config.md) below. If you skipped that part, replace the nickname with your [`username@hostname`](ssh-login.md) everywhere, including before the `:`.

For this example, I'm assuming I can run this little job in a shared folder under my home directory on the cluster. Check **where your center wants you to run jobs** first. If it's somewhere else, use that full path instead, e.g., `/path/to/my_project`.

Run these one at a time. The first command makes a folder on the cluster, then returns me to my laptop. If `mkdir` says the folder already exists, check what's in it before copying anything!! `scp` can overwrite files.

::::{tab-set}
:sync-group: lab-cluster

:::{tab-item} OSCER/Sooner
:sync: sooner

```bash
ssh ou mkdir my_project
```

```bash
scp ala.xyz job.slurm ou:my_project/
```

For large transfers, check OSCER's [data mover instructions](https://www.ou.edu/oscer/using-the-cluster/login-nodes).
:::
:::{tab-item} Pete
:sync: pete

```bash
ssh osu mkdir my_project
```

```bash
scp ala.xyz job.slurm osu:my_project/
```

For large transfers, see the Globus instructions in the [Pete tutorial](https://hpcc.okstate.edu/pete-tutorial).
:::
:::{tab-item} Brandeis HPCC
:sync: brandeis

```bash
ssh hpcc mkdir my_project
```

```bash
scp ala.xyz job.slurm hpcc:my_project/
```
:::
::::

The second command copies **both files** into that folder. For example, `hpcc:my_project/` means `~/my_project/` on Brandeis HPCC. Leaving the path blank (`hpcc:`) copies the files into my remote home directory.

<figure class="qs-video cli-video hpc-video">
  <video controls playsinline preload="metadata">
    <source src="../../_static/videos/hpc-ssh.mp4" type="video/mp4">
    <a href="../../_static/videos/hpc-ssh.mp4">Download the video (MP4)</a>
  </video>
  <figcaption>Simulated cluster session with the login prompts left out. I check my shortcut with <code>ssh -G hpcc</code>, copy both files to the folder I just made, then log in and check with <code>ls</code>. Watch the prompt change from <code>laptop</code> to <code>login01</code> and back when I type <code>exit</code>.</figcaption>
</figure>

## Command Execution with `ssh`

Did my files make it there?? I could log in, type `cd ~/my_project` and `ls`, then `exit`. Or I could do the whole thing from my laptop in one line.

::::{tab-set}
:sync-group: lab-cluster

:::{tab-item} OSCER/Sooner
:sync: sooner

```bash
ssh ou ls -l my_project/
```
:::
:::{tab-item} Pete
:sync: pete

```bash
ssh osu ls -l my_project/
```
:::
:::{tab-item} Brandeis HPCC
:sync: brandeis

```bash
ssh hpcc ls -l my_project/
```
:::
::::

I still have to authenticate. Once `ls` is done, I'm back at the prompt on my laptop. If I see `ala.xyz` and `job.slurm`, I'm ready to [submit my job](slurm.md)!

(hpc-download-results)=
## Download the results

Come back to this part **after the job finishes**. Open a local terminal tab **on your laptop**. Say Slurm gave me job number `12345` and I have a file called `12345.out` in `my_project`. Use your own job number and pick a new filename on your laptop.

::::{tab-set}
:sync-group: lab-cluster

:::{tab-item} OSCER/Sooner
:sync: sooner

```bash
scp ou:my_project/12345.out ala-12345.out
```
:::
:::{tab-item} Pete
:sync: pete

```bash
scp osu:my_project/12345.out ala-12345.out
```
:::
:::{tab-item} Brandeis HPCC
:sync: brandeis

```bash
scp hpcc:my_project/12345.out ala-12345.out
```
:::
::::

Now I can type `cat ala-12345.out` on my laptop. The file on the cluster is still called `12345.out`.

:::{dropdown} What if I have a whole folder of results?

I usually use `rsync` for folders I copy over and over again. Say I want everything under `my_project/` on Brandeis HPCC. On my laptop I'd preview the transfer first.

```bash
rsync -avni hpcc:my_project/ results/
```

Replace `hpcc` with `ou` or `osu` for the other clusters. The trailing slash on `my_project/` tells `rsync` to copy the *contents* into `results/`. The `n` means dry run. Nothing's been copied yet!

If the list looks right, remove the `n` and run `rsync -avi hpcc:my_project/ results/`. This can overwrite local files. By default, `rsync` skips files whose sizes and modification times match.
:::

**More notes** · [SSH shortcuts](ssh-config.md) · [`scp`](../01-commandline/commands/scp.md) · [`rsync`](../01-commandline/commands/rsync.md) · [Slurm](slurm.md)
