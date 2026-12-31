# `apptainer shell`

```bash
apptainer shell ubuntu.sif
```

Now I'm **inside** the [container](apptainer.md). Here's what I check before trying to debug anything.

```bash
cat /etc/os-release
pwd
ls
exit
```

`exit` brings me back to the original shell. If `pwd` and `ls` gave me the same thing inside and outside, did I even get into the container??

Probably! Apptainer normally makes my home directory and current working directory available inside the container. My cluster can change those defaults.

## Where did that environment variable come from?

From the original shell, pick one of these.

| What I want to try | Command |
| --- | --- |
| Leave most of my shell's environment variables behind | `apptainer shell --cleanenv ubuntu.sif` |
| Start with an empty home and temporary directories and a minimal `/dev` | `apptainer shell --contain ubuntu.sif` |
| Both | `apptainer shell --contain --cleanenv ubuntu.sif` |
| Make my current folder available at `/work` | `apptainer shell --bind "$PWD:/work" ubuntu.sif` |

A read-only image doesn't make my [mounted folders](app-bind-mount.md) read-only. If I delete a file from my shared home directory inside the container.... it's gone outside too!!

**More notes** · [Writable sandbox](app-build.md) · [Run one command](app-run.md) · [Shell options](https://apptainer.org/docs/user/1.5/cli/apptainer_shell.html)
