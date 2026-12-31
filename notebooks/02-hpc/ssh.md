# `ssh`: HPC Remote Access

## What is `ssh`?

I have two terminal tabs open on my laptop. I type `ls` in one of them and see `ala.xyz`. I type `ls` in the other one and.... where the hell did my file go??

In the second tab I used `ssh` (Secure Shell) to [log into the supercomputer](ssh-login.md). Now the two tabs are talking to two different computers!

| What I type | First tab (my laptop) | Second tab (after `ssh`) |
| --- | --- | --- |
| `hostname` | My laptop's name | The login node's name |
| `cd ~` | Go to my home directory here | Go to my home directory on the cluster |
| `ls` | List my files here | List my files over there |

I typed `cd ~` twice and ended up in two different places. `~` stands for my home directory **on the computer where my shell is running**. This is why we'll [copy our files over](ssh-copy.md).

## What is `Slurm`?

If I'm already logged into the supercomputer, why can't I just start my simulation??

We share the [login node](architecture.md). I use it to edit my input files, submit jobs and check on them. [Slurm](slurm.md) decides when and where my job runs on the **compute nodes**.

Once Slurm accepts my batch job, I can type `exit` to log out and close my laptop. I'll log back in later to check the output.

**More notes** · [First login](ssh-login.md) · [SSH shortcuts](ssh-config.md) · [Transfer files](ssh-copy.md) · [Permission denied](ssh-identity.md)

