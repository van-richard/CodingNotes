# Git for version control

```text
job.slurm
job_final.slurm
job_final2.slurm
job_final2_USE_THIS_ONE.slurm
```

## which one was the final version again??

...and what did I even change between `job_final.slurm` and `job_final2.slurm`??

Let's say my job was running just fine on the supercomputer, but I only asked for 5 minutes and it timed out. I want to change that to 15 minutes. I also want to remember what I changed and why.

This is what I use **Git** for. I can keep the filename `job.slurm` and save both versions in the history of my project (my *repository*). Each time I save a snapshot with Git, I make a **commit**.

[GitHub](https://github.com/) is one place I can share that repository. We can do this whole example on a laptop without a GitHub account or access to a supercomputer!

## Setup

Download a fresh copy of {download}`job.slurm <../../../static/commandline/job.slurm>`. I'm assuming your browser saved it in Downloads. If you already edited the file in [Vim](../vim/vi.md), hang on to that copy and start here with the 5-minute version. We're only changing the script. We won't actually submit a job!

::::{tab-set}
:sync-group: quickstart-os

:::{tab-item} macOS
:sync: macos

In Terminal, check whether you already have Git and go to Downloads.

```bash
git --version
cd ~/Downloads
```

If you use Homebrew and need Git, you can install it with `brew install git`.
:::
:::{tab-item} Windows/WSL
:sync: wsl

Open your Linux terminal in WSL. Replace `van` with the name of your Windows user folder.

```bash
git --version
cd "/mnt/c/Users/van/Downloads"
```

If you need Git inside Ubuntu, you can install it there with `sudo apt install git`.
:::
:::{tab-item} Linux
:sync: linux

In your terminal, check whether you already have Git and go to Downloads.

```bash
git --version
cd ~/Downloads
```

If you need Git, use your distribution's package manager. On Ubuntu, I'd use `sudo apt install git`.
:::
::::

Check the filename and the time limit first.

```bash
ls
grep -- '--time' job.slurm
```

I get `#SBATCH --time=00:05:00`. If your browser added a number to the filename, use that name in the `grep` and `cp` commands, e.g., `"job (1).slurm"`. The `--` tells `grep` that `--time` is what I'm searching for.

### Make a repository

I'm making a new folder called `git-ala` in my home directory. If you already have one, pick another name. The `&&` means I only run the next command if the previous one worked.

```bash
mkdir ~/git-ala && cp job.slurm ~/git-ala/job.slurm && cd ~/git-ala
```

Once you're in the new folder, tell Git to start keeping track of this project.

```bash
git init
git status --short
```

```text
?? job.slurm
```

Those question marks mean Git sees the file, but isn't tracking it yet.

:::{dropdown} First time using Git? Tell it who you are!

Git puts a name and email address on your commits. Check what you have set.

```bash
git config user.name
git config user.email
```

If either one is missing, set it before you commit. Replace the example name and email with the ones you want on your commits. Anyone you share the history with can see these!

```bash
git config user.name "Your Name"
git config user.email "you@example.edu"
```

These settings apply to this repository. Add `--global` after `git config` if you want a default for your other projects too. I also like to use `git config --global core.editor vim` to set my editor.
:::

### Save the 5-minute version

```bash
git add job.slurm
git diff --staged
git commit -m "Request 5 minutes for the alanine job"
```

- `git add` picks out what I want in the next commit. This is called *staging*.
- `git diff --staged` shows me what I'm about to commit. Since this is a new file, I see the whole script! If Git opens a scrollable view, press `q` to get back out.
- `git commit` saves the staged version in the history. I use `-m` to leave myself a message.

## What did I change?

```bash
vim job.slurm
```

Change `00:05:00` to `00:15:00`, save and quit. Need a reminder? [Here's how I do this in Vim](../vim/vi.md).

Back at the prompt, check what changed.

```bash
git diff
```

Look for these two lines in the output. The `-` line is what I had before and the `+` line is what I just saved in Vim.

```diff
-#SBATCH --time=00:05:00
+#SBATCH --time=00:15:00
```

Now stage the change and look again.

```bash
git add job.slurm
git diff
git diff --staged
```

Wait.... why didn't `git diff` print anything this time??

:::{figure} ../../../static/images/cli-git.svg
:alt: Saving changes the time limit in the file from 5 to 15 minutes. Git add stages the change. Git commit saves it locally. Git push can then share the commit on GitHub.
:width: 100%
:align: center

`git diff` compares the file I'm editing to the staged copy. After `git add` they match! `git diff --staged` compares the staged copy to the last commit, so I still see the change from 5 to 15 minutes.
:::

If I edit the file again before committing, I'll need to `git add` it again to include those edits.

```bash
git commit -m "Request 15 minutes after a timeout"
git log --oneline
```

Two commits, one file!! To see what changed between the two commits, I can use `git diff HEAD~1 HEAD -- job.slurm`. `HEAD` is where I am now and `HEAD~1` is one commit back.

What about `git push` in the figure? That's for [sharing commits with a remote repository](git-pullpush.md). We haven't connected this folder to GitHub, so we're done here!

**More notes** · [Branching](git-branch.md) · [Our CC-ATS example](git-ccats.md) · [GitHub and other Git commands](git-pullpush.md)
