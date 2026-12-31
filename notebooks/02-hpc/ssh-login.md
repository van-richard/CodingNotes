# Accessing the HPC 

## Remote Login

Accessing the supercomputer can be done on your laptop, in the comfort of your bed. The command is `ssh`, which stands for "Secure Shell protocol".

It has the following format:

```bash
ssh username@hostname
```

Where,

1. `username` is the username (whatever you made when applying for the account)
2. `@` is always between `username` and `hostname`
3. `hostname` is the name and IP address of the supercomputer


**Example** For my username, `van`, the command would be:
```bash
ssh van@hostname
```

## What is the *hostname*?

It depends on the computing center. In Oklahoma, you can access Oscer (`schooner.oscer.ou.edu`) or Pete (`pete.hpc.okstate.edu`) by:

::::{tab-set} 
:::{tab-item} Oscer/Schooner
:sync: key1
```bash 
ssh username@schooner.oscer.ou.edu 
```
:::
:::{tab-item} Pete
:sync: key2
```bash
ssh username@pete.hpc.okstate.edu
```
:::
::::

## Task: Accessing the HPC
 
Try logging into one of the supercomputers. Change the `hostname` to `pete.hpc.okstate.edu` or `schooner.oscer.ou.edu`.

My username is `van`, so logging in looks like this:

::::{tab-set} 
:::{tab-item} Oscer/Schooner
:sync: key1
```bash 
ssh van@schooner.oscer.ou.edu 
```
:::
:::{tab-item} Pete
:sync: key2
```bash
ssh van@pete.hpc.okstate.edu
```
:::
::::

:::{note}
On the first login attempt, you may get a prompt like this:

```text
The authenticity of host 'pete.hpc.okstate.edu' cannot be established.
 ED25519 key fingerprint is SHA256:...
 Are you sure you want to continue connecting (yes/no)?
```

Check the fingerprint with your computing center first! If it matches, type `yes` and press enter. Your computer will remember the host key in `~/.ssh/known_hosts`.

:::
