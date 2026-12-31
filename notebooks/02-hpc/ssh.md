# `ssh`: HPC Remote Access

Two key points when using the supercomputer:

1. We access the computers remotely with our terminal
2. Slurm is used to manage jobs on the cluster

## What is `ssh`?

To log in remotely to a supercomputer, we use the command `ssh` (Secure Shell) in the terminal. The syntax is `ssh username@hostname`.

First, open your terminal and follow the [login directions for OSCER/Schooner, Pete or Brandeis HPCC](ssh-login.md). For example, at Brandeis, I'd use `ssh username@hpcc.brandeis.edu`. Change `username` to yours!!

## What is `Slurm`?

High-performance computing centers have many different users with different needs. How do we decide who gets to use which CPUs, GPUs and memory?

Slurm is like a traffic cop for computers. It's a software system used in big computer clusters, like those in data centers or supercomputers. Slurm helps manage and allocate the computing resources, like processors and memory, to different tasks or jobs that people want to run on the cluster.

Imagine a busy intersection where the traffic cop directs cars to different lanes or tells them when to go. Slurm does something similar but for computer tasks, making sure they don't crash into each other and efficiently use the available resources, so everything runs smoothly. It helps coordinate and schedule who gets to use the computers and when.

For us, the users, some key points when using Slurm are:

1. Job Submission/Management
2. Resource Allocation/Utilization
3. Scripting and Automation

