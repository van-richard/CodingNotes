# HPC

## wait.... where did my job go??

Remember the [two oxygens in alanine dipeptide](../01-commandline/toc.md)? On my laptop, I typed `grep -n '^O ' ala.xyz` and there they were.

I put the exact same command in [that file we edited in Vim](../01-commandline/vim/vi.md), logged into the supercomputer, submitted my job and got this....

```text
$ sbatch job.slurm
Submitted batch job 12345
```

That's it?? Where are my oxygens??

`12345` is my **job ID**. I'm still on the **login node**. Slurm will pick a **compute node** to run my script when the resources I asked for are available.

<figure class="qs-video cli-video hpc-video">
  <video controls playsinline preload="metadata">
    <source src="../../_static/videos/hpc-slurm.mp4" type="video/mp4">
    <a href="../../_static/videos/hpc-slurm.mp4">Download the video (MP4)</a>
  </video>
  <figcaption>Simulated cluster session with the wait and queue listing shortened. Follow job 12345 in <code>squeue</code>. My job goes from pending (<code>PD</code>) to running (<code>R</code>) and then disappears. This example is so small you'd probably miss the whole thing!!</figcaption>
</figure>

## How did I get a file from a different computer?

I put `#SBATCH --output=%j.out` in my script. Slurm replaces `%j` with the job ID. Once the job finishes, here's what I see in the folder I submitted it from.

```text
$ hostname
login01
$ cat 12345.out
compute07
/home/student/my_project
10:O          0.27431       -0.56825        0.48031
11:O         -3.70495        1.85032       -0.89391
```

There they are!! But look at the first two lines of the file. I also put `hostname` and `pwd` in my script. My job ran on `compute07` and I can read the results on `login01` because both computers have access to the same **shared folder**.

Did I really need a supercomputer to look through 22 atoms? no. I'd much rather figure out how all this works **before** I submit a two-day simulation :-)

## Where do I start?

You can follow the example without an account. If you're trying it on your cluster, you'll need {download}`ala.xyz <../../static/quickstart/ala.xyz>` and {download}`job.slurm <../../static/commandline/job.slurm>`. Check {ref}`what your computing center requires <before-i-submit>` before you submit anything!

| What I'm trying to do | Where I'd go |
| --- | --- |
| Figure out what I'm logging into | [Cluster architecture](architecture.md) |
| Log in for the first time | [SSH](ssh-login.md) |
| Stop typing that ridiculously long address | [My SSH config](ssh-config.md) |
| Get my files there and my results back | [File transfers](ssh-copy.md) |
| Find the program I need | [Modules](module.md) |
| Submit a job and find out if it worked | [Slurm](slurm.md) |
| Run JupyterLab on a compute node | [Remote Jupyter](slurm-jupyter.md) |
