# Terminal, Shell, & Bash

## wtf is terminal?

Say I want to know what's in my Downloads folder. I can open it with my mouse and look around. Or I can type a command and get a list of the files.

Same folder. Same files. So why would I ever want to type all that??

Well... what if I have to do the same thing in 100 different folders? I can put the commands in a file (a *shell script*) and have the computer repeat them for me. This is where being lazy comes in handy :-)

- **Terminal** is the app I open to type commands.
- A **shell** is the program that reads those commands and runs them.
- **Bash** is the shell I use in these notes. You might have another one, like `zsh`. Either one is fine for the examples here.

### Example: Opening the Terminal App

Pick your computer. You can just look at the examples for now!

::::{tab-set}
:sync-group: quickstart-os

:::{tab-item} macOS
:sync: macos

Press `Command` + `Space`, type `Terminal` and hit `Enter`. On a Mac using Zsh, your prompt might end in `%`. Mine usually ends in `$`.

<figure class="qs-terminal">
  <samp><b>van@mac ~ %</b> <strong>pwd</strong><br>/Users/van<br><b>van@mac ~ %</b> <span></span></samp>
  <figcaption>The prompt is in teal. I typed <code>pwd</code> in yellow and hit Enter. The line underneath is the answer.</figcaption>
</figure>
:::
:::{tab-item} Windows/WSL
:sync: wsl

Open **Windows Terminal** and select your Linux distribution (e.g., Ubuntu) from the dropdown. This example uses a Linux shell through [Windows Subsystem for Linux (WSL)](https://learn.microsoft.com/en-us/windows/wsl/install). If you see `PS C:\` you're in PowerShell.

<figure class="qs-terminal">
  <samp><b>van@laptop:~$</b> <strong>pwd</strong><br>/home/van<br><b>van@laptop:~$</b> <span></span></samp>
  <figcaption>The prompt is in teal. I typed <code>pwd</code> in yellow and hit Enter. The line underneath is the answer.</figcaption>
</figure>

Don't see Ubuntu? You can keep reading without installing it. We'll use WSL for the Linux commands in these notes.
:::
:::{tab-item} Linux
:sync: linux

Search for **Terminal** in your applications. On Ubuntu you can also try `Ctrl` + `Alt` + `T`. Depending on your desktop, your terminal app might be called Console or Konsole.

<figure class="qs-terminal">
  <samp><b>van@linux:~$</b> <strong>pwd</strong><br>/home/van<br><b>van@linux:~$</b> <span></span></samp>
  <figcaption>The prompt is in teal. I typed <code>pwd</code> in yellow and hit Enter. The line underneath is the answer.</figcaption>
</figure>
:::
::::

## $SHELL

The part before the cursor is your **prompt**. Please don't type my username, the computer name, or the `$` with the command!! The prompt comes back when the shell is ready for your next command.

::::{dropdown} What does it look like on my MacBook?
:::{figure} ../../static/images/terminal-window.png
:alt: My MacBook prompt with arrows pointing to the computer name, username and cursor.

The little box after the `$` is where I start typing.
:::
::::

:::{figure} ../../static/gif/terminal-header.gif
:figwidth: 95%
:align: center
:name: terminal-header
:alt: Terminal prints Hello World, passes 2 + 2 to a calculator, and displays the login shell.

On my MacBook, (1) `echo` prints “Hello World”, (2) `|` passes “2 + 2” to `bc -l` (calculator), (3) `echo $SHELL` shows my login shell, and (4) cowboy.
:::

You can have several terminal tabs open. If I change folders in one tab, the other tab stays where it was. Ask me how many times I've forgotten this...

## Navigating

Two commands I use ALL the time. `pwd` stands for *print working directory* and `ls` lists what's in it.

<figure class="qs-video">
  <video controls playsinline preload="metadata">
    <source src="../../_static/videos/quickstart-pwd-ls.mp4" type="video/mp4">
    <a href="../../_static/videos/quickstart-pwd-ls.mp4">Download the video (MP4)</a>
  </video>
  <figcaption>First I ask where I am (<code>pwd</code>), then what’s in that folder (<code>ls</code>). You can see my Desktop, Documents, and Downloads.</figcaption>
</figure>

| What I want to know | What I type |
| --- | --- |
| Where am I? | [`pwd`](../01-commandline/commands/pwd.md) |
| What's in here? | [`ls`](../01-commandline/commands/ls.md) |
| How do I go into that folder? | [`cd`](../01-commandline/commands/cd.md) followed by its name |
| How do I go back up one level? | `cd ..` |

## What are Paths?

A **path** is the address of a file or folder. `~` is shorthand for your home directory. Let's say I downloaded a file called `1aki.pdb` with my browser.

::::{tab-set}
:sync-group: quickstart-os

:::{tab-item} macOS
:sync: macos

| In Finder | In Terminal |
| --- | --- |
| Home → Downloads | `~/Downloads` |
| My file | `/Users/van/Downloads/1aki.pdb` |
:::
:::{tab-item} Windows/WSL
:sync: wsl

| In File Explorer | In Ubuntu (WSL) |
| --- | --- |
| `C:\Users\van\Downloads` | `/mnt/c/Users/van/Downloads` |
| My file | `/mnt/c/Users/van/Downloads/1aki.pdb` |

Your Windows and Linux usernames can be different! [Windows files in WSL](https://learn.microsoft.com/en-us/windows/wsl/filesystems) are separate from your Linux home folder.
:::
:::{tab-item} Linux
:sync: linux

| In the file manager | In Terminal |
| --- | --- |
| Home → Downloads | `~/Downloads` |
| My file | `/home/van/Downloads/1aki.pdb` |
:::
::::

An **absolute path** starts at the root (`/`). A **relative path** starts wherever you are. Once I'm inside the folder containing my file, I can just type `less 1aki.pdb`. Press `q` to get back out!

## File Management

::::{dropdown} What were those commands for copying, moving, etc.?
| Command | What it does |
| --- | --- |
| [`mkdir`](../01-commandline/commands/mkdir.md) | Make a new folder |
| [`cp`](../01-commandline/commands/cp.md) | Copy a file |
| [`mv`](../01-commandline/commands/mv.md) | Move or rename a file |
| [`rm`](../01-commandline/commands/rm.md) | Delete a file |

:::{caution}
`rm` skips the Trash. If you're unsure where you are, run `pwd` and `ls` first. You don't have to delete anything for this section!
:::
::::

**More notes** · [Command glossary](../01-commandline/commands/toc.md) · [Bash scripts](../01-commandline/bash/bash.md) · [Text editors](02vim.md)
