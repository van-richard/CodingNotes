# Cluster architecture

## How many computers did I just log into??

One.

When I say "I'm on Pete", which computer am I actually on? Try `hostname`. I might log in again tomorrow and get a different answer!

In high performance computing (**HPC**), a **cluster** is a collection of computers, or *nodes*, connected by a network. In [Quickstart](../00-quickstart/03Supercomputer.md) we followed a job from my laptop to a compute node. Let's take a closer look at what the computers share.

:::{figure} ../../static/images/hpc-cluster.svg
:width: 100%
:alt: My laptop connects to login01 by SSH. Slurm assigns the job to compute07. The login and compute nodes can all reach my_project on shared storage. Only compute07 can see its local disk.

In this example I can log out, log back in on `login02` and still find my `12345.out`. I didn't copy it to all three computers!!
:::

| Where am I? | What do I do here? |
| --- | --- |
| My laptop | Open a terminal, [log in](ssh-login.md) and [transfer files](ssh-copy.md) |
| Login node | Edit my files, submit jobs and check on them. Other people are logged in here too! |
| Compute node | Run my calculations using the resources assigned to my job |

**Slurm** keeps track of the jobs waiting in the *queue* and decides where and when they can run. A *partition* is a group of nodes with rules about which jobs can use them. A node can belong to more than one partition. [`sinfo`](../01-commandline/commands/sinfo.md) shows me how my cluster is set up.

The nodes communicate over a network. If a simulation runs on two nodes, the program may have to send information back and forth at every step. This is where a fast connection between the nodes (the *interconnect*) comes in handy. My laptop's Wi-Fi has absolutely nothing to do with how fast those two nodes talk to each other!

## What's inside a compute node?

:::{figure} ../../static/images/hpc-node.svg
:width: 100%
:alt: An example node has a CPU with eight cores, system RAM, a GPU with its own memory, a local disk and a network connection to other nodes and shared storage.

I made up a small node so I wouldn't have to draw 128 cores. Some nodes have multiple CPUs, some have several GPUs and plenty of them don't have a GPU at all.
:::

- A **CPU** (central processing unit) contains *cores* that can do work independently. A core may support more than one hardware thread. Depending on how Slurm is configured, one "CPU" in a request can mean a core or a hardware thread.
- **RAM** is the working memory my program uses. Loading an entire trajectory into memory can take a ridiculous amount of RAM. Sometimes I only need one frame at a time!
- A **GPU** (graphics processing unit) can do many similar calculations in parallel. Some of the programs we use for molecular dynamics have GPU versions. Check which program you're actually running!
- **Disk space** is where I save the trajectory. I can have plenty of disk space and still run out of memory.

:::{dropdown} I asked for 8 CPUs.... why isn't my job 8 times faster??

Remember `grep` in our job script? I can ask Slurm for 8 CPUs and the same little `grep` command will happily keep using one. The program has to know how to divide up the work.

Even if it does, some parts may still have to run one at a time. I'd try a short run with 1, 2 and 4 CPUs and compare the time for the **same amount of work** before asking for more.

[`lscpu`](../01-commandline/commands/lscpu.md) tells me about the computer I'm on. Check the {ref}`Slurm request <how-many-cpus>` to see what I asked for. Don't assume I get the whole computer!!
:::

## Where do I put my files?

Say I'm running a [molecular dynamics simulation](../00-quickstart/08BasicMD.md). I have a small input file, a huge trajectory and a plot I want to keep. I probably wouldn't put all three in my home directory.

| Folder | What I might put there | What I'd check first |
| --- | --- | --- |
| Home (`$HOME`) | My dotfiles and small scripts | What's my quota? |
| Project or group space | Inputs and results I want to share with the group | Who has access? Is it backed up? |
| Shared scratch | Trajectories I'm currently working on | When are old files removed? |
| Node-local scratch | Temporary files for a running job | How do I copy the results back before the job ends? |

"Scratch" by itself doesn't tell me whether two nodes can see the same files. The paths, quotas, backups and cleanup policies depend on the computing center. Keep another copy of anything you can't afford to lose!!

For our first job, I'll use a small folder that the login and compute nodes can both see. The script **and** `ala.xyz` need to be there. [`sbatch`](https://slurm.schedmd.com/sbatch.html) sends Slurm my script. It doesn't go looking for my molecule on my laptop.

**More notes** · [Logging in](ssh.md) · [Transfer files](ssh-copy.md) · [How Slurm works](https://slurm.schedmd.com/overview.html)
