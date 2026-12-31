# Accessing the HPC

## Remote Login

Accessing the supercomputer can be done on your laptop, in the comfort of your bed. The command is `ssh`, which stands for Secure Shell.

```bash
ssh username@hostname
```

- `username` is the one you use at the computing center. It might be different from the one on your laptop!
- `@` goes between your username and the hostname.
- `hostname` tells `ssh` which computer to connect to.

## What is the *hostname*?

It depends on the computing center. Pick the one you have an account with and change `username` to yours.

<!-- cluster-logins -->
::::{tab-set}
:sync-group: lab-cluster

:::{tab-item} OSCER/Sooner
:sync: sooner

[University of Oklahoma](https://ou.edu/oscer/getting-started/machine-access)

You may have seen Schooner in my older notes. OSCER recommends [Sooner for logins](https://www.ou.edu/oscer/using-the-cluster/login-nodes).

```bash
ssh username@sooner.oscer.ou.edu
```
:::
:::{tab-item} Pete
:sync: pete

[Oklahoma State University](https://hpcc.okstate.edu/pete-tutorial)

```bash
ssh username@pete.hpc.okstate.edu
```
:::
:::{tab-item} Brandeis HPCC
:sync: brandeis

[Brandeis University](https://guides.library.brandeis.edu/science/hpc)

```bash
ssh username@hpcc.brandeis.edu
```
:::
::::
<!-- /cluster-logins -->

## Task: Accessing the HPC

Open a [terminal on your laptop](../00-quickstart/01terminal.md) and type the command above. If you're using Windows/WSL, open your Linux terminal.

:::{note}
On your first login attempt, you may get a prompt like this one from Pete.

```text
The authenticity of host 'pete.hpc.okstate.edu' cannot be established.
 ED25519 key fingerprint is SHA256:...
 Are you sure you want to continue connecting (yes/no)?
```

Check the fingerprint with your computing center first! If it matches, type `yes` and press Enter. Your computer will remember the host key in `~/.ssh/known_hosts`.
:::

Follow your computing center's login instructions. If you're asked for a password, you won't see anything as you type. Yes, it's working!!

Once you're in, try `hostname` and `pwd`. The login node might have a slightly different name from the one you typed above. When you're done, type `exit` to get back to your laptop.

Tired of typing that whole address? I just type `ssh hpcc` for Brandeis. Here's how I set up my [SSH configuration file](ssh-config.md).
