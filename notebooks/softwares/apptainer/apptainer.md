# Apptainer

:::{index} ! Apptainer, ! containers
:::

## Run

```bash
apptainer exec ubuntu.sif cat /etc/os-release
```

The cluster runs one version of Linux, but my program needs a bunch of libraries I installed on Ubuntu. Am I going to ask the computing center to switch to Ubuntu for me??

An *image* is the file I made with the software and libraries in it. Here it's `ubuntu.sif`. [Apptainer](https://apptainer.org/docs/user/1.5/) lets me start a *container* from that image. The command above reads Ubuntu's `/etc/os-release`. I'm still using the kernel on the computer I logged into.

## Build

If I forgot how I made `ubuntu.sif` in the first place....

```bash
apptainer build ubuntu.sif docker://ubuntu:22.04
```

I usually build on my own Linux machine, [copy the image over](../../02-hpc/ssh-copy.md) and use it in my [Slurm job](../../02-hpc/slurm.md). Check what your computing center allows and make sure the image matches the CPU architecture you're using.

| What I keep forgetting | Where I put it |
| --- | --- |
| Make a SIF file or a writable sandbox | [Build](app-build.md) |
| Run one command or use the image's default script | [Run and exec](app-run.md) |
| Open a terminal inside the container | [Shell](app-shell.md) |
| Get to my scratch folder | [Bind mounts](app-bind-mount.md) |
| Mount a whole Conda environment from one file | [SquashFS](app-squashfs.md) |
| Start something in the background and stop it later | [Instances](app-instance.md) |
