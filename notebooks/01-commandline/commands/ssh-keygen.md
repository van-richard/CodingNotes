# ssh-keygen

## Generate an SSH key pair

Some computing centers let you use an SSH key to log in. First, check the center's instructions for the type of key they accept and how to register it.

On **my laptop**, I check what's already there.

```bash
ls -la ~/.ssh
```

If the folder doesn't exist yet, that's fine. If I already have keys, I don't want to overwrite them!

For example, `ssh-keygen -t rsa` creates an RSA key pair. If I choose the default filename, I get two files.

| File | What it's for |
| --- | --- |
| `~/.ssh/id_rsa.pub` | The public key I can register with the computing center |
| `~/.ssh/id_rsa` | My private key. This stays on my laptop!! |

To display the fingerprint of that public key, use `ssh-keygen -lf ~/.ssh/id_rsa.pub`.

**More notes** · [Commands](toc.md) · [Remote login](ssh.md) · [Check loaded keys](../../02-hpc/ssh-identity.md)
