# Commands

Am I supposed to memorize all of these??

no.

There's a search bar at the top of this website for a reason :-)

**On this website**, press `Ctrl+K` (`Command+K` on a Mac) and type a command, e.g., `grep`. Forgot the name? Try searching for what you want to do, e.g., `rename file` or `upload`.

Here are a few I use all the time. Click the command for more examples.

::::{tab-set}
:::{tab-item} Folders

| What I want to do | Example |
| --- | --- |
| See which folder I'm in | [`pwd`](pwd.md) |
| List files and their sizes | [`ls -lh`](ls.md) |
| Go back to the previous folder | [`cd -`](cd.md) |
| Make a folder called `runs` | [`mkdir runs`](mkdir.md) |
:::
:::{tab-item} Files

| What I want to do | Example |
| --- | --- |
| Make a copy | [`cp job.slurm test.slurm`](cp.md) |
| Rename the copy | [`mv test.slurm old.slurm`](mv.md) |
| Delete it (check the name first!!) | [`rm -i old.slurm`](rm.md) |
| Make an empty file if it doesn't exist | [`touch notes.txt`](touch.md) |
:::
:::{tab-item} Read

| What I want to do | Example |
| --- | --- |
| Print a short file | [`cat job.slurm`](cat.md) |
| Scroll through a long one | [`less prod.mdout`](less.md) |
| Read the first 5 lines | [`head -n 5 ala.xyz`](head.md) |
| Read the last 5 lines | [`tail -n 5 prod.mdout`](tail.md) |
:::
:::{tab-item} Search

| What I want to do | Example |
| --- | --- |
| Find the oxygens | [`grep -n '^O ' ala.xyz`](grep.md) |
| Print just their x-coordinates | [`awk '$1 == "O" {print $2}' ala.xyz`](awk.md) |
| Preview a change to the time limit | [`sed 's/00:05:00/00:15:00/' job.slurm`](sed.md) |
| Sort a column of numbers | [`sort -n distances.txt`](sort.md) |
:::
:::{tab-item} SSH & transfers

| What I want to do from my laptop | Example |
| --- | --- |
| Log into Brandeis HPCC | [`ssh username@hpcc.brandeis.edu`](ssh.md) |
| Upload a file | [`scp ala.xyz username@hpcc.brandeis.edu:`](scp.md) |
| Download a folder's contents | [`rsync -av username@hpcc.brandeis.edu:runs/ runs/`](rsync.md) |

Change `username` to yours. For Sooner, Pete, and Brandeis, see [SSH logins](../../02-hpc/ssh-login.md) and [file transfers](../../02-hpc/ssh-copy.md).
:::
:::{tab-item} HPC

| What I want to do | Example |
| --- | --- |
| See which programs are available | [`module avail`](module.md) |
| Check the partitions | [`sinfo`](sinfo.md) |
| Submit a prepared job | [`sbatch job.slurm`](sbatch.md) |
| Find my jobs | [`squeue -u "$USER"`](squeue.md) |
| Cancel one of them | [`scancel JOB_ID`](scancel.md) |

Check your computing center's [Slurm](../../02-hpc/slurm.md) requirements before submitting anything. Only replace `JOB_ID` with the number of a job you actually want to cancel.
:::
::::

**More notes** · [Command line](../toc.md) · [Bash](../bash/bash.md) · [HPC](../../02-hpc/toc.md)
