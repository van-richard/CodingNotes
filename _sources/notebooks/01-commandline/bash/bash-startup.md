# Dotfiles

I finally got my terminal set up the way I like it, opened another tab and.... where did everything go??

Try this in **Bash**.

```bash
alias ll='ls -lh'
ll
```

I just gave `ls -lh` a nickname, or *alias*. It works in this terminal. If I open another one, Bash has to learn about `ll` all over again.

To keep my aliases, [functions](bash-functions.md) and other settings, I put them in my startup files. They're called **dotfiles** because the filenames start with a period. Try `ls -a ~` to see the hidden files in your home directory.

## Which file does Bash read?

A terminal can start a *login* or *non-login* shell depending on how it's set up. If I'm sitting there typing commands at a prompt, I'm using an *interactive* shell.

| How I started Bash | What it normally reads |
| --- | --- |
| Login shell, e.g., `bash --login` | `/etc/profile`, then the first readable file out of `~/.bash_profile`, `~/.bash_login` and `~/.profile`, in that order |
| Interactive non-login shell, e.g., typing `bash` at my prompt | `~/.bashrc` |
| Running a script with `bash job.sh` | Usually neither of my interactive startup files. I put the setup my script needs in the script. |

From a Bash prompt I can check which kind I have.

```bash
if shopt -q login_shell; then
    echo "Login shell"
else
    echo "Non-login shell"
fi
```

::::{tab-set}
:sync-group: quickstart-os

:::{tab-item} macOS
:sync: macos

On a Mac, check which shell you're using first. If it's Zsh, it has its own startup files, including `~/.zshrc`. I use `bash` to try these Bash examples.
:::
:::{tab-item} Windows/WSL
:sync: wsl

Open your Linux distribution in Windows Terminal. `~` here is your Linux home directory inside WSL. Check for an existing `~/.bashrc` there.
:::
:::{tab-item} Linux
:sync: linux

On Linux I check for both `~/.profile` and `~/.bashrc`. Ubuntu accounts often have these already. Look for a line in `~/.profile` that reads `~/.bashrc`.
:::
::::

:::{important}
Read what's already there first! If Bash was reading `~/.profile` and I make a new `~/.bash_profile`, which one is it going to read next time I log in?

On the supercomputer, I have a separate home directory and the computing center may have put important settings in my startup files. I don't copy my MacBook's dotfiles over the ones on the cluster.
:::

## ~/.bash_profile

In my login shell I want the same shortcuts I use in my other Bash sessions. Here's the part of my `.bash_profile` that takes care of that.

```bash
if [ -f ~/.bashrc ]; then
    source ~/.bashrc
fi
```

The `if` statement checks that the file exists. `source` reads and runs the commands in **this** shell. I only need this in one direction. If `.bashrc` also sources `.bash_profile`, I'll be going in circles....

## ~/.bashrc

Here's where I could put `alias ll='ls -lh'`, along with the functions from the [previous page](bash-functions.md). Personally, I have enough aliases that I keep them in their own file.

```bash
if [ -f ~/.bash_aliases ]; then
    source ~/.bash_aliases
fi
```

If I edit `~/.bashrc`, I can check the syntax with `bash -n ~/.bashrc`. This only checks the syntax of that one file. Once I've checked the changes, I can open a new Bash session or type `source ~/.bashrc` to apply them here.

## ~/.bash_aliases

A few shortcuts I can use on a computer with Bash.

```bash
alias ll='ls -lh'
alias recent='ls -ltr'
```

If I forget what an alias does, I use `type recent`. To get rid of it in this session I can type `unalias recent`. To keep it from coming back, I also remove that line from my aliases file.

On a cluster with Slurm I could add `alias myjobs='squeue -u "$USER"'`. This saves me a lot of typing. See [`squeue`](../commands/squeue.md) for what the output means.

## What is `PATH`?

When I type `python`, how does Bash know which Python I meant?

```bash
type -a python
echo "$PATH"
```

`PATH` is a list of directories separated by colons. When Bash looks for an external program, it searches those directories in order. Adding a directory at the beginning changes which copy it finds first. This is one reason my answer can change when I [activate a Conda environment](../../00-quickstart/04PythonConda.md)!

:::{dropdown} A few things in my MacBook's startup files

These are examples from my setup. Check your own paths and software versions before borrowing any of them.

```{code-block} bash
:caption: From my ~/.bash_profile

export BASH_SILENCE_DEPRECATION_WARNING=1
export CLICOLOR=1
export LSCOLORS=ExGxCxDxCxegedabagaced

if [ -x /opt/homebrew/bin/brew ]; then
    eval "$(/opt/homebrew/bin/brew shellenv)"
fi
```

Here's an example from my `~/.bashrc`. I put GNU sed ahead of the copy of sed that comes with macOS.

```bash
export PATH="/opt/homebrew/opt/gnu-sed/libexec/gnubin:$PATH"
```

And here are some of my older shortcuts. The last three have filters for copying specific files with [`rsync`](../commands/rsync.md). I'd preview the results with `-n` first.

```{code-block} bash
:caption: From my ~/.bash_aliases

# aliases
alias myconda='eval "$(/Users/van/Programs/miniforge3/bin/conda shell.bash hook)"; conda activate'

# software
alias chimera="/Applications/Chimera.app/Contents/MacOS/chimera"
alias chimerax="/Applications/ChimeraX-1.5.app/Contents/MacOS/ChimeraX"
alias iqmol="/Applications/IQmol.app/Contents/MacOS/IQmol"
alias vmd="/Applications/VMD\ 1.9.4.app/Contents/MacOS/startup.command"

# rsync
alias rsyncnc='rsync -auvim --include "*/" --include "*/*nc" --exclude "*/*.*" --exclude "*/sinr*" --exclude "*/*/" --exclude "*/*" --exclude "*/*.out" --exclude "*/*.err"'
alias rsynccv='rsync -auvim --include "*/" --include "*/*cv" --exclude "*/*.*" --exclude "*/sinr*" --exclude "*/*/" --exclude "*/*" --exclude "*/*.out" --exclude "*/*.err"'
alias rsyncqm='rsync -auvim --exclude "*/qmhub/" --exclude "*/qmhub/*/" --exclude "*/qmhub/*/*"'
```
:::

**More notes** · [Login shells](../commands/chsh.md) · [Functions](bash-functions.md) · [Vim's dotfile](../vim/vi-vimrc.md)
