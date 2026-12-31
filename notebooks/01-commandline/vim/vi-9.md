# Do I have Vim?

Try this in the terminal on the computer where you want to edit the file.

```bash
command -v vi
command -v vim
```

If I see `/usr/bin/vim`, for example, my shell knows where to find Vim. To see which version I have, I use

```bash
vim --version | head -n 1
```

I used Vim 9 for [the videos](vi.md). You don't need version 9 just to edit a file!

## What if I only have `vi`?

Try `vi notes.txt`. You can still use `i` to type, `Esc` to stop inserting text and `:wq` followed by `Enter` to save and quit. A few of my shortcuts, e.g., Visual mode, depend on which editor your computer runs when you type `vi`.

If you want Vim on your **own laptop**, here are a few options.

::::{tab-set}
:sync-group: quickstart-os

:::{tab-item} macOS
:sync: macos

Check `command -v vim` first. If you need Vim and already use Homebrew, you can install it with `brew install vim`.
:::
:::{tab-item} Windows/WSL
:sync: wsl

Open your Linux terminal in WSL. If you're using Ubuntu, try `sudo apt update` followed by `sudo apt install vim`. This installs Vim in Ubuntu.
:::
:::{tab-item} Linux
:sync: linux

Use your distribution's package manager. On Ubuntu or Debian I'd use `sudo apt update` followed by `sudo apt install vim`.
:::
::::

## What about the supercomputer?

Installing Vim on my laptop doesn't install it on the cluster. Check again after [logging in](../../02-hpc/ssh-login.md). If you can't find it, ask the computing center which editors or modules are available.

**More notes** · [Editing in Vim](vi.md) · [My dotfile](vi-vimrc.md)
