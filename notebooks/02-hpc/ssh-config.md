# Configuration File

I have multiple supercomputer accounts. Do I remember all the hostnames? Absolutely not.

The `ssh` program gets its configuration from the command line, your `~/.ssh/config` file, and the system's `/etc/ssh/ssh_config` file, in that order. For most options, the first value it finds wins.

On **your laptop**, open the configuration file with [`vi`](../00-quickstart/02vim.md). If you use WSL, do this in the same Linux terminal you use for `ssh`.

```bash
mkdir -p ~/.ssh
vi ~/.ssh/config
```

Here's an example. Keep the entries you need, change `username` to your username at each center and save the file. If you already have a `config` file, add your new entries above any `Host *` defaults.

```text
Host ou
  HostName schooner.oscer.ou.edu
  User username

Host osu
  HostName pete.hpc.okstate.edu
  User username

Host hpcc
  HostName hpcc.brandeis.edu
  User username

Host *
  ServerAliveInterval 90
  StrictHostKeyChecking ask
```

`Host` is the nickname I picked. `HostName` is the actual address and `User` tells `ssh` which account to use. The last two options under `Host *` tell SSH to check in after 90 seconds of inactivity and ask before saving a new host key.

Now to log in, I just type

::::{tab-set}
:sync-group: lab-cluster

:::{tab-item} OSCER/Schooner
:sync: schooner

```bash
ssh ou
```
:::
:::{tab-item} Pete
:sync: pete

```bash
ssh osu
```
:::
:::{tab-item} Brandeis HPCC
:sync: brandeis

```bash
ssh hpcc
```
:::
::::

You still have to [authenticate with the computing center](ssh-login.md). This just saves you some typing!!
