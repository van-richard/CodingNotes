# Supercomputers

Let's say my simulation takes 2 days to run on my laptop. Great!.... Now I want to run 100 of them.

This is where **high performance computing (HPC)** comes in handy. A cluster is a bunch of computers (called *nodes*) connected together. If I have 100 independent simulations, I can run several of them at the same time.

## What is `ssh`?

I can access the supercomputer from my laptop, in the comfort of my bed. I open a [terminal](01terminal.md) and use `ssh` (Secure Shell) to log in.

Pick your computing center. The part after the `@` is the *hostname*. Change `username` to your username on that cluster!!

```{include} ../02-hpc/ssh-login.md
:start-after: <!-- cluster-logins -->
:end-before: <!-- /cluster-logins -->
```

Same command on macOS, Windows (inside WSL), and Linux. If you don't have an account yet, just keep reading. For your first login, see [Accessing the HPC](../02-hpc/ssh-login.md).

## wait... am I still on my laptop?

Yes and no. The terminal window is still on your laptop. Once you've logged in, the commands you type in that window run on the **login node**. Open another terminal tab and try `hostname` in each one. See the difference?

| What I want to know | Command |
| --- | --- |
| Which computer am I on? | `hostname` |
| What folder am I in? | `pwd` |
| How do I get back to my laptop? | `exit` |

:::{important}
We share the login node! I use it to edit files, submit jobs and check on them. Run your simulations on **compute nodes**. Your computing center will tell you where to keep your files.
:::

Do I have to install all my programs again?? A lot of them are already installed on the cluster. Once you're on a compute node, `module avail` lists the software you can load as **modules**.

## What is `Slurm`?

Slurm is like a traffic cop for computers. I tell it what I want to run, how many CPUs or GPUs I'll need, how much memory, and for how long. My request goes into a queue. When it's my turn, Slurm runs my script on the compute node(s) it assigned me. This is what I mean by *submitting a job*.

:::{figure} ../../static/images/quickstart-hpc.svg
:width: 100%
:alt: SSH connects my laptop to a login node. I submit a script with sbatch, Slurm queues it, and a compute node runs it and saves the output on shared storage.
:align: center

Say my job number is `12345` and my script specifies `#SBATCH --output=%j.out`. Slurm replaces `%j` with the job number. From the same shared folder, I can read the output with `cat 12345.out`.
:::

:::{dropdown} What were those commands that all start with an s again?

| On a cluster using Slurm | What it does |
| --- | --- |
| `sinfo` | Show the partitions (groups of nodes) and their status |
| `sbatch job.slurm` | Submit my job script and give me a job ID |
| `squeue -u "$USER"` | Show my queued and running jobs |
| `scancel JOB_ID` | Cancel a job using its ID. Double check that number first!! |

I usually use the extension `.slurm` to remind myself that the script contains instructions for Slurm. Look for lines starting with `#SBATCH` in the [example scripts](../02-hpc/slurm.md).
:::

Once Slurm accepts my batch job, I can log out. I don't have to leave my laptop open for 2 days!!

**More notes** · [SSH shortcuts](../02-hpc/ssh-config.md) · [Transfer files](../02-hpc/ssh-copy.md) · [Modules](../02-hpc/module-overview.md) · [Slurm scripts](../02-hpc/slurm.md)
