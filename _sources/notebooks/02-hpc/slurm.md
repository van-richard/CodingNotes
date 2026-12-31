# Slurm — HPC Job Manager

:::{index} ! Slurm job
:::

## My first Slurm job

I spent all this time learning how to use the [command line](../01-commandline/toc.md). Why can't I just log in and run my simulation??

Because you and I might both be logged into the **same computer**. Now imagine the entire lab doing this....

[Slurm](https://slurm.schedmd.com/overview.html) is the job scheduler. I tell it what resources I need and give it a script. Once those resources are available and it's my turn, Slurm runs the script on the [compute node(s)](architecture.md) it assigned me. The resources I get for that job are called an *allocation*.

Let's try this with {download}`job.slurm <../../static/commandline/job.slurm>` and {download}`ala.xyz <../../static/quickstart/ala.xyz>`. I'm using the original 5-minute script from [Vim](../01-commandline/vim/vi.md).

1. [Copy both files](ssh-copy.md) from your laptop to a shared working folder on the cluster. I'm using `~/my_project` for this example. Use a location your center allows for jobs.
2. [Log in](ssh-login.md) and go to that folder. Run the following on the **login node**.

```bash
cd ~/my_project
pwd
ls -l ala.xyz job.slurm
```

If you can't find one of the files, stop here and check the path and spelling. [`sbatch`](https://slurm.schedmd.com/sbatch.html) submits a copy of my script. It doesn't make a copy of `ala.xyz`. If I move the molecule while the job is waiting, I'm going to have a problem!

## Slurm scripts

Here's what's in `job.slurm`.

```{literalinclude} ../../static/commandline/job.slurm
:language: bash
:emphasize-lines: 2-4
```

### Directives (`#SBATCH`)

Wait.... I thought anything after a `#` was a comment??

It is to Bash! Slurm reads the `#SBATCH` lines (called *directives*) before Bash runs the script. Put them at the top, before the first command. Once Slurm gets to `hostname` it stops looking for directives.

| What's in my script | What I'm asking for |
| --- | --- |
| `#!/bin/bash` | Use Bash to run this script. |
| `#SBATCH --job-name=ala` | Call the job `ala` so I can find it in the queue. |
| `#SBATCH --time=00:05:00` | Give me up to 5 minutes of running time. Time spent waiting in the queue doesn't count. |
| `#SBATCH --output=%j.out` | Put the output in a file named after my job ID. Errors go there too unless I specify a separate file with `--error`. |
| `hostname` and `pwd` | Tell me which computer and folder I'm running in. |
| `grep -n '^O ' ala.xyz` | Print the two lines starting with an O and a space, along with their line numbers. |

I like the extension `.slurm` because it reminds me to use `sbatch`. Typing `bash job.slurm` would run the commands right where I'm sitting, ignoring all those resource requests. **Please don't do that with your simulation on a login node!!**

(pre-installed-softwares)=
:::{dropdown} Where do I load my software?

If I need a particular [module](module-overview.md), I put the `module load` command **after** all the directives and **before** the command that uses the program. I can also include `module list` so I have a record of what I loaded. We don't need a special module for `grep`.
:::

(before-i-submit)=
## Before I submit

On the login node I use [`sinfo`](../01-commandline/commands/sinfo.md) to see the partitions. The `*` marks the default one. Leave the `*` off the name if you put it in your script!

The little script above relies on the cluster's defaults. Check whether you need to add a partition, account, memory request or other directives. Here's what I'd check for a **single CPU** job.

::::{tab-set}
:sync-group: lab-cluster

:::{tab-item} OSCER/Sooner
:sync: sooner

- Check [OSCER's partitions](https://www.ou.edu/oscer/using-the-cluster/partitions) against `sinfo` and pick a CPU partition your account can use.
- Check the [current job examples](https://www.ou.edu/oscer/using-the-cluster/submitting-jobs) for the software environment and any container directive you need. Don't assume the partition in an older Schooner script is still the right one!
:::
:::{tab-item} Pete
:sync: pete

- Check the [Pete tutorial](https://hpcc.okstate.edu/pete-tutorial) for file locations and job submission.
- Pete's [FAQ](https://hpcc.okstate.edu/faq) suggests the `express` partition for short tests. If it's available to you, a 5-minute test is a good example of when I'd add `#SBATCH --partition=express`.
:::
:::{tab-item} Brandeis HPCC
:sync: brandeis

- Check which CPU partition and account your group uses. Having a [Brandeis HPCC account](https://guides.library.brandeis.edu/science/hpc) doesn't mean you can submit jobs to every node you see in `sinfo`.
- Check your group's sample script for any required directives and confirm where to run the job. Here's where to [ask HPCC for help](https://brandeis.teamdynamix.com/TDClient/171/Portal/Requests/Service/3643/High-Performance-Computing).
:::
::::

:::{dropdown} My group gave me a partition and an account. Where do I put them?

Open `vim job.slurm` and add the lines you need right below `#!/bin/bash`. Replace the names in capital letters with the ones your group gave you.

```bash
#SBATCH --partition=PARTITION_NAME
#SBATCH --account=ACCOUNT_NAME
```

The Slurm account tells the center which project to charge for the job. This can be different from the username you log in with! If your center doesn't require these lines and the defaults work for you, leave them out.
:::

## Slurm commands

### Submit a job

From the folder with both files, type

```bash
sbatch job.slurm
```

```text
Submitted batch job 12345
```

I made up the job number and the computer names for this example. Use **your** job ID from here on out. If `sbatch` gave you an error instead, check the message and the directives before trying again.

### Why is my job pending?

```bash
squeue -u "$USER"
```

Here are the columns I usually look at in [`squeue`](../01-commandline/commands/squeue.md).

```text
JOBID    NAME   ST   TIME   NODELIST(REASON)
12345    ala    PD   0:00   (Priority)
```

`PD` means *pending*. Here other jobs have higher priority. You might see `(Resources)` if the resources you asked for aren't available yet. Don't keep submitting the same job!! Each successful `sbatch` gives you another job ID.

I hit the Up arrow and Enter to check again a little later.

```text
JOBID    NAME   ST   TIME   NODELIST(REASON)
12345    ala    R    0:01   compute07
```

`R` means *running*. Now I can see which node I got. I can even log out of the cluster. My batch job keeps going!

:::{dropdown} oh.... I submitted the wrong file

Check the job ID and name with `squeue -u "$USER"`. If `12345` really is the job I want to stop, I'd type `scancel 12345`. [`scancel`](../01-commandline/commands/scancel.md) works on pending and running jobs. Check the queue again afterwards.
:::

### My job disappeared.... did it work?

This example might finish before you even type `squeue`. A failed job can disappear from the queue too! Back in the folder where I submitted the job, I'd check

```bash
cat 12345.out
```

```text
compute07
/home/student/my_project
10:O          0.27431       -0.56825        0.48031
11:O         -3.70495        1.85032       -0.89391
```

Same two oxygens I found on my laptop! {ref}`Here's how I copy the output back <hpc-download-results>`.

If your center has [Slurm accounting](https://slurm.schedmd.com/sacct.html) enabled, you can also check the job's history.

```bash
sacct -j 12345 --format=JobID,State,ExitCode
```

Look for the row with your job ID. You might see extra rows for individual steps, e.g., `12345.batch`.

| What I see | What I check |
| --- | --- |
| `COMPLETED` and `0:0` | The script exited successfully. Did I get the results I expected? |
| `FAILED` | Read the output and any separate error log. What was the first error? |
| `TIMEOUT` | Did I reach my time limit? Can I restart the simulation from a saved file? |
| `OUT_OF_MEMORY` | How much memory did I request? Am I trying to read a whole trajectory at once? |
| `ala.xyz: No such file or directory` in the log | Look at the `pwd` line in the output. Is that where I put `ala.xyz`? |

The first number in `ExitCode` is the exit status and the second is the signal number. Bash normally returns the status of the last command it ran. If my simulation failed and my script ended with a successful `echo "Done!"`, guess what I'd see....

(how-many-cpus)=
## How many CPUs do I ask for?

Let's say I have 4 CPUs. Am I running **one program with 4 threads** or **4 processes**? The total looks the same. The way I run my program is different!

:::{figure} ../../static/images/hpc-allocation.svg
:width: 100%
:alt: One task with four CPUs and four tasks with one CPU each both request four CPUs. A GPU job also requests a GPU for software that can use it.

A *task* is usually one process. `--cpus-per-task` gives each task room for its threads. Requesting the CPUs is only half of it. I still have to tell my program how to use them.
:::

Here are a few **alternative** sets of directives for one node. Pick the one that matches your program. These are snippets to compare, so keep the job name, time, output and any site requirements in your script.

::::{tab-set}
:::{tab-item} One CPU
```bash
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=1
```

One copy of `grep` looking at one small file. This is plenty for our example!
:::
:::{tab-item} Threads
```bash
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=4
```

One program using 4 threads. For an OpenMP program, I'd put `export OMP_NUM_THREADS="$SLURM_CPUS_PER_TASK"` after the directives, before starting the program. Check how your program sets its thread count.
:::
:::{tab-item} Multiple tasks
```bash
#SBATCH --nodes=1
#SBATCH --ntasks=4
#SBATCH --cpus-per-task=1
```

Four processes. `sbatch` still runs my script once. On a cluster configured for it, `srun -n 4 hostname` would launch 4 copies of `hostname`. All 4 would print the same node name here! For an MPI calculation, check which launcher your center recommends.
:::
:::{tab-item} GPU
```bash
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=1
#SBATCH --gres=gpu:1
```

One CPU and one GPU in this example. Check the GPU partition, request syntax and how many CPUs your application needs. Use the GPU version of the program. I wouldn't request a GPU to run `grep`!!
:::
::::

:::{dropdown} What about memory and exclusive nodes?

If I ask for 4 GB of RAM, is that for the whole node or for each CPU? Depends on the option I use!

- `--mem=4G` requests 4 GB of memory per node. `--mem-per-cpu` requests memory per allocated usable CPU. Pick one.
- `--exclusive` normally reserves whole nodes for my job. I can still be limited to the memory I requested.
- `--mem=0` requests all the available memory on each allocated node. Yes, zero!!

These can be expensive requests. Check the [sbatch options](https://slurm.schedmd.com/sbatch.html) and your center's rules before asking for a whole node.
:::

**More notes** · [Watch the job run](toc.md) · [Modules](module.md) · [Remote Jupyter](slurm-jupyter.md) · [A QM/MM example on Pete](../04-simulation/claisen.md)
