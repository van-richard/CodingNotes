(permission-denied-identify-file)=
# Permission denied (Identity file)

I *know* I typed my password correctly....

First thing I check is the username. Guess how many times I've tried to log into the right computer with the wrong account....

## Is SSH using my shortcut?

On my laptop, I check [my SSH configuration](ssh-config.md). I'm using `hpcc` here. Replace it with `ou` or `osu` for the other clusters.

```bash
ssh -G hpcc | grep -E '^(user|hostname|identityfile|identitiesonly) '
```

- Is `user` my **cluster** username?
- Does `hostname` show `hpcc.brandeis.edu`? If it just says `hpcc`, check the spelling of `Host hpcc` and where you saved `~/.ssh/config`. Using WSL? Check the file in your Linux home directory.
- If I set an `IdentityFile`, do I see the right filename? SSH can list several default filenames here even if those files don't exist.

## Permission denied (publickey)

If your center uses [SSH keys](ssh-autologin.md), check that you registered the public key for the right account. Does the matching private key still exist on your laptop?

For example, if I named mine `cluster_rsa`, I can compare the fingerprint of the public key with the ones in my SSH agent.

```bash
ssh-keygen -lf ~/.ssh/cluster_rsa.pub
ssh-add -l
```

| What I see | What I'd check next |
| --- | --- |
| `No such file or directory` | Check the filename with `ls -la ~/.ssh`. Yours might be different! |
| `The agent has no identities` | My agent is running. I can add my key with `ssh-add -t 1h ~/.ssh/cluster_rsa`. |
| `Could not open a connection to your authentication agent` | My shell can't reach an agent. I can still specify my private key with `IdentityFile` in my config. |

If your center uses passwords or multi-factor authentication, check its [login instructions](ssh-login.md) before trying again. Generating another key won't fix a locked account!

## I didn't even get a password prompt!!

| Message | What I'd check |
| --- | --- |
| `Could not resolve hostname` | Did I spell the hostname or shortcut correctly? Am I connected to the right network? |
| `Connection timed out` | Does the center require a VPN? Is there scheduled maintenance? |
| `REMOTE HOST IDENTIFICATION HAS CHANGED` | Stop and check the new host fingerprint with the center before reconnecting. |

That last one is about the **server's** identity. Don't just delete the old host key and try again!!

If you're stuck, send the computing center the hostname, the error message and when it happened. Keep your password, MFA codes and private key to yourself.

**More notes** · [First login](ssh-login.md) · [SSH configuration](ssh-config.md) · [SSH keys](ssh-autologin.md)
