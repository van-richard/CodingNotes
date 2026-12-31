(automate-login-no-password)=
# SSH keys (optional)

:::{index} ! SSH keys
:::

I just set up `ssh hpcc`. Why am I still getting asked for my password??

The [shortcut](ssh-config.md) tells SSH **where** I want to log in and **which account** to use. I still have to prove that it's my account!

Some computing centers let me do this with an SSH key pair. Check with your center first. They may require a particular key type, their own registration process or multi-factor authentication (MFA). You can skip this page if you're using their usual password and MFA login.

## Generate Keys

On **my laptop**, I check what I already have.

```bash
mkdir -p ~/.ssh
ls -la ~/.ssh
```

If my center accepts RSA keys, here's how I'd use [`ssh-keygen`](../01-commandline/commands/ssh-keygen.md) to make a 4096-bit RSA key pair. I'm calling mine `cluster_rsa`. If either of the filenames below already exists, pick a different name!! Don't overwrite an existing key.

```bash
ssh-keygen -t rsa -b 4096 -f ~/.ssh/cluster_rsa
```

When prompted, enter a strong **passphrase** and confirm it. This protects the private key on your laptop. It's separate from the password for your account on the cluster.

| File | What do I do with it? |
| --- | --- |
| `~/.ssh/cluster_rsa.pub` | Register this **public key** with the center. |
| `~/.ssh/cluster_rsa` | Keep this **private key** on my laptop. Never send it to anyone!! |

## Which one do I copy again??

The one ending in `.pub`. If your computing center asks you to paste your public key into a form, copy the whole line printed by

```bash
cat ~/.ssh/cluster_rsa.pub
```

Follow your center's instructions to finish registering it. When I log in, SSH uses my private key to sign a request. The server checks the signature with my registered public key. The private key stays on my laptop.

Since I picked a custom filename, I tell SSH which key to use with `IdentityFile` in [my configuration file](ssh-config.md).

## So now I'm typing a passphrase every time??

If I have an SSH agent running on my laptop, I can ask it to hold the key in memory for an hour. It can then sign requests for me during that time.

```bash
ssh-add -t 1h ~/.ssh/cluster_rsa
ssh-add -l
```

The first command prompts me for the passphrase. The second lists fingerprints of keys in the agent. I can try [logging in](ssh-login.md) again using my shortcut. The computing center might still ask me for another authentication factor.

**More notes** · [Permission denied](ssh-identity.md) · [`ssh-add` options](https://man.openbsd.org/ssh-add) · [`ssh-keygen` options](https://man.openbsd.org/ssh-keygen)
