# command line

## wait.... why am I still typing everything??

Remember those two oxygens in [`ala.xyz`](../00-quickstart/07XYZFiles.md)?

I could open the file, scroll through it, and count how many times I see an oxygen. There are only 22 atoms. Simple yeah?

Now suppose I gave you 100 of these files....

Personally, I'm way too lazy for that :-)

The **command line** is where I type instructions for my computer. [Bash](bash/bash.md) is the shell that reads those instructions. Once I figure out how to do something for one file, I can have Bash do it for the other 99.

## Let's find those oxygens

If you want to follow along, here's my {download}`ala.xyz <../../static/quickstart/ala.xyz>`. You can also just watch the video. No supercomputer account needed!

:::::{dropdown} I downloaded it.... where am I supposed to type this?

Open your [terminal](../00-quickstart/01terminal.md). I'm assuming the file went to Downloads.

::::{tab-set}
:sync-group: quickstart-os

:::{tab-item} macOS
:sync: macos

On my Mac I'd type

```bash
cd ~/Downloads
```
:::
:::{tab-item} Windows/WSL
:sync: wsl

In Ubuntu (WSL), replace `van` with your Windows user folder name.

```bash
cd "/mnt/c/Users/van/Downloads"
```
:::
:::{tab-item} Linux
:sync: linux

If your browser saved the file under Downloads in your home directory, use

```bash
cd ~/Downloads
```
:::
::::

Type `ls` and check the spelling. If your browser renamed it `ala (1).xyz`, you'll need to use that filename in quotes.
:::::

| What I want to know | What I type |
| --- | --- |
| Where am I? | [`pwd`](commands/pwd.md) |
| What's in here? | [`ls`](commands/ls.md) |
| What's inside this file? | [`less ala.xyz`](commands/less.md) (press `q` to get out) |
| Which lines start with an oxygen? | [`grep -n '^O ' ala.xyz`](commands/grep.md) |

```bash
grep -n '^O ' ala.xyz
```

```text
10:O          0.27431       -0.56825        0.48031
11:O         -3.70495        1.85032       -0.89391
```

:::{figure} ../../static/images/cli-command.svg
:width: 100%
:alt: grep finds matching lines. The -n option prints line numbers. The quoted pattern matches a capital O and a space at the start of a line in ala.xyz.

That little space after the `O` is intentional!! The single quotes keep it in the pattern. `^` tells `grep` to look at the beginning of the line.
:::

So I found the oxygens on lines 10 and 11. What if I just want to know **how many**?

<figure class="qs-video cli-video">
  <video controls playsinline preload="metadata">
    <source src="../../_static/videos/cli-oxygen.mp4" type="video/mp4">
    <a href="../../_static/videos/cli-oxygen.mp4">Download the video (MP4)</a>
  </video>
  <figcaption>Watch my cursor. I type <code>al</code> and hit Tab to finish the filename. Then I use the Up arrow to get my last command back and add <code>| wc -l</code>.</figcaption>
</figure>

```bash
grep -n '^O ' ala.xyz | wc -l
```

I get `2`. The pipe (`|`) sends the two lines that `grep` found to `wc -l`, which counts them. That's a lowercase `L`, by the way.

## How do I stop using my mouse?

For starters, quit retyping the same command over and over again!! Here are the shortcuts I use at a Bash prompt with the default key bindings.

| Key | What it does |
| --- | --- |
| `Tab` | Finish a filename. Try it twice if more than one name matches. |
| `↑` / `↓` | Go back and forth through previous commands. |
| `Ctrl+R` | [Search my command history](bash/bash.md) by typing part of a command. |
| `Ctrl+A` / `Ctrl+E` | Jump to the beginning or end of the line. |
| `Ctrl+U` | Erase from the cursor back to the beginning. |
| `Ctrl+C` | Cancel what I'm typing or interrupt a foreground program. |
| `Ctrl+L` | Clear the screen. My previous commands are still in my history. |

On my MacBook I use the **Control** key for these too! If you're inside Vim, the keys do completely different things.

## Am I on my laptop or the supercomputer?

I have two terminal tabs open. In one of them I've logged into a supercomputer using [`ssh`](../02-hpc/ssh-login.md). Guess how many times I've typed a perfectly good command in the wrong tab....

| What I type | On my laptop | After I log in with `ssh` |
| --- | --- | --- |
| `hostname` | My computer's name | The remote computer's name |
| `pwd` | My current folder here | My current folder over there |
| `ls` | My local files | Files in that remote folder |
| `exit` | Leave my current shell | End the SSH session and return to my laptop |

Downloading `ala.xyz` on my laptop doesn't put it on the supercomputer! Here's how to [copy it over](../02-hpc/ssh-copy.md).

## Where do I go from here?

- [Bash](bash/bash.md) — I figured it out for one file. What about the other 99?
- [vi/vim](vim/vi.md) — How do I edit my job script from the terminal?
- [Git](git/git.md) — What did I change in that script yesterday?
- [Commands](commands/toc.md) — I forgot the command again.
- [HPC](../02-hpc/toc.md) — How do I actually run the job?

## helpful books, you can take my copy

- *Learn Bash the Hard Way* by Ian Miell
- *Learning the vi and Vim Editors*, 8th Edition by Arnold Robbins and Elbert Hannah
