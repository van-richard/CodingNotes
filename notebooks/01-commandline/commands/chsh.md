---
keywords: SHELL, $SHELL, shell, Shell, bash, zsh, csh
---

# chsh

## Change your login shell

If you're on a Mac and see `zsh`, you're fine! You can follow along with my Bash examples by starting Bash in your current terminal.

```bash
bash
```

Once you're inside Bash, `echo "$BASH_VERSION"` prints the version. Type `exit` to go back to your previous shell.

## Which shell am I using?

```bash
echo "$SHELL"
```

`$SHELL` usually tells you your **login shell**. It can still say `/bin/zsh` after you've started Bash in that window!

If you actually want to change the default for future logins, `chsh -s /bin/bash` is an example on a system that lists `/bin/bash` in `/etc/shells` and allows the change. On a cluster, check with your computing center first.

**More notes** · [Commands](toc.md) · [Bash startup files](../bash/bash-startup.md) · [Terminal basics](../../00-quickstart/01terminal.md)
