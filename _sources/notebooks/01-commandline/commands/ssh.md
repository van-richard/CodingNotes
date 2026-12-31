# ssh

## Log in to a supercomputer

Open a terminal on your laptop. The command is `ssh username@hostname`. Pick the cluster you have an account with and change `username` to yours!!

```{include} ../../02-hpc/ssh-login.md
:start-after: <!-- cluster-logins -->
:end-before: <!-- /cluster-logins -->
```

For the first connection, see [Accessing the HPC](../../02-hpc/ssh-login.md). Once I'm in, I use `hostname` to double check which computer I'm on and `pwd` to check which folder I'm in.

Type `exit` to log out. If you have several tabs open, try `hostname` in each of them. Ask me how many times I've typed a command in the wrong tab...

**More notes** · [Commands](toc.md) · [SSH shortcuts](../../02-hpc/ssh-config.md) · [Transfer files](../../02-hpc/ssh-copy.md)
