(configuration-file)=
# SSH configuration file

I have multiple supercomputer accounts. Do I remember all the hostnames? Absolutely not.

| What I used to type | What I type now |
| --- | --- |
| `ssh username@sooner.oscer.ou.edu` | `ssh ou` |
| `ssh username@pete.hpc.okstate.edu` | `ssh osu` |
| `ssh username@hpcc.brandeis.edu` | `ssh hpcc` |

## Where do I put these shortcuts?

On **your laptop**, open the configuration file with [`vi`](../00-quickstart/02vim.md). If you use WSL, do this in the same Linux terminal you use for `ssh`.

```bash
mkdir -p ~/.ssh
vi ~/.ssh/config
```

Here's an example. Keep the entries you need, change `username` to your username at each center and save the file. If you already have a `config` file, add your new entries above any `Host *` defaults.

```text
Host ou
  HostName sooner.oscer.ou.edu
  User username

Host osu
  HostName pete.hpc.okstate.edu
  User username

Host hpcc
  HostName hpcc.brandeis.edu
  User username
```

- `Host` is the nickname I picked. Pick something you'll remember!!
- `HostName` is the actual address.
- `User` tells `ssh` which account to use. Mine could be different on all three computers.

The `ssh` program gets its configuration from the command line, your `~/.ssh/config` file, and the system's `/etc/ssh/ssh_config` file, in that order. For most options, the first value it finds wins.

## Did SSH read my config?

I can check with [`ssh -G`](https://man.openbsd.org/ssh#G) before I even log in. It prints a ridiculous amount of information, so I use [`grep`](../01-commandline/commands/grep.md) to pick out the two lines I care about.

::::{tab-set}
:sync-group: lab-cluster

:::{tab-item} OSCER/Sooner
:sync: sooner

```bash
ssh -G ou | grep -E '^(user|hostname) '
```

I should see my username and `sooner.oscer.ou.edu`. Now I can log in with `ssh ou`.
:::
:::{tab-item} Pete
:sync: pete

```bash
ssh -G osu | grep -E '^(user|hostname) '
```

I should see my username and `pete.hpc.okstate.edu`. Now I can log in with `ssh osu`.
:::
:::{tab-item} Brandeis HPCC
:sync: brandeis

```bash
ssh -G hpcc | grep -E '^(user|hostname) '
```

For example, if my username were `student`, I'd get

```text
user student
hostname hpcc.brandeis.edu
```

Now I can log in with `ssh hpcc`.
:::
::::

You still have to [authenticate with the computing center](ssh-login.md). This just saves you some typing!! The same nicknames work with [`scp` and `rsync`](ssh-copy.md) too.

## A few more things I keep in my config

:::{dropdown} My SSH connection keeps dropping when I'm away from the keyboard

If the connection goes quiet, I can have SSH check in periodically. Here's an example for just my three shortcuts. I'd put this **after** the three individual entries and before `Host *`.

```text
Host ou osu hpcc
  ServerAliveInterval 90
  ServerAliveCountMax 3
```

After 90 seconds without hearing from the server, SSH sends a message asking for a response. After about three unanswered intervals, SSH disconnects. These are called *keepalives*. The center can still log me out after its own idle time limit.

Remember, I can disconnect on purpose once I've submitted a [batch job](slurm.md)!
:::

:::{dropdown} Which SSH key am I using?

Only do this if your center allows [SSH keys](ssh-autologin.md) and you've already registered your public key. Say my private key for Brandeis is called `~/.ssh/cluster_rsa`. I'd add the last two lines **inside my existing `Host hpcc` entry**.

```text
Host hpcc
  HostName hpcc.brandeis.edu
  User username
  IdentityFile ~/.ssh/cluster_rsa
  IdentitiesOnly yes
```

`IdentityFile` points to the key on my laptop. `IdentitiesOnly yes` limits SSH to the configured identities, which comes in handy if my SSH agent has a bunch of other keys loaded.

See [`ssh_config`](https://man.openbsd.org/ssh_config) for the rest of the options.
:::

**More notes** · [Transfer files](ssh-copy.md) · [SSH keys](ssh-autologin.md) · [Troubleshooting](ssh-identity.md)
