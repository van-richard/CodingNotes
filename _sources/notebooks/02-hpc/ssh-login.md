# Accessing the HPC

:::{index} ! first login, ! SSH login
:::

## Remote Login

Accessing the supercomputer can be done on your laptop, in the comfort of your bed. The command is `ssh`, which stands for Secure Shell.

You'll need an account at the computing center. If you don't have one yet, use the links below to get started or just follow along. At Brandeis, here's where to [request HPCC access](https://brandeis.teamdynamix.com/TDClient/171/Portal/Requests/Service/3643/High-Performance-Computing). Check whether you need to be on campus or connected to your university's VPN.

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

(task-accessing-the-hpc)=
## First SSH login

Open a [terminal on your laptop](../00-quickstart/01terminal.md). On macOS or Linux, open Terminal. On Windows, open your Linux terminal in WSL. Type `hostname` first, then run the `ssh` command for your cluster.

:::{note}
On your first login attempt, you may get a prompt like this one from Pete.

```text
The authenticity of host 'pete.hpc.okstate.edu' cannot be established.
 ED25519 key fingerprint is SHA256:...
 Are you sure you want to continue connecting (yes/no)?
```

The fingerprint identifies the server's **host key**. I left out the actual fingerprint here. Check the one on your screen with your computing center first! If it matches, type `yes` and press Enter. Your computer will remember the host key in `~/.ssh/known_hosts`.
:::

Follow your computing center's login instructions, including any multi-factor authentication (MFA) prompts. If you're asked for a password, you won't see anything as you type. Yes, it's working!!

Once you're in, try

```bash
hostname
pwd
```

Same computer as before?? The first command gives me the name of the login node. It might be slightly different from the address I typed above. The second tells me where I am on that computer.

Type `exit` and try `hostname` one more time. I'm back on my laptop!

Tired of typing that whole address? I just type `ssh hpcc` for Brandeis. Here's how I set up my [SSH configuration file](ssh-config.md).

**More notes** · [Permission denied and other login problems](ssh-identity.md) · [Copy files](ssh-copy.md)
