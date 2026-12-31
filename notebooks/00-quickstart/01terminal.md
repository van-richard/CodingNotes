# Terminal, Shell, & Bash

:::{figure} ../../static/gif/terminal-header.gif
---
figwidth: 75%
align: center
name: terminal-header
alt: Running echo and piping a calculation to bc in Terminal on macOS
---

Example of the command line in the `Terminal` app on macOS. On my MacBook, I type each command after the `$` and hit `[enter]`. (1) `echo "Hello World"` prints `Hello World`, (2) the `|` (pipe) passes `2 + 2` to `bc -l` (calculator), (3) `echo $SHELL` tells me my login shell is `/bin/bash`, and (4) cowboy.
:::

- In this section, we'll delve into the basics of the terminal, its role, and why it's crucial in computational research.

- Approaches to "using" computer programs:
    - A common way makes use of a Graphical User Interface (GUI)
        - Programs that use a mouse and keyboard with on-screen menus, buttons, sliders, etc.
        - Relies on the user to click on-screen options for specific instructions
    - Alternatively, computer programs can be operated via the Command Line Interface (CLI)
        - Uses text-based instructions, only requiring input from the keyboard
        - Often used for computing many files or automating repetitive tasks.


## wtf is terminal?

- Terminal is a graphical-based application, providing access to the CLI
    - This is preinstalled on MacOS as the `terminal` app
    - Windows has variations called `Command Prompt` and `PowerShell`  

- Using command line is a fundamental tool in computational research, offering advantages like:
    - More control in running applications
    - Faster management across operating systems (OS)
    - Ability to automate repetitive tasks (scripting)

### Example: Opening the Terminal App

You can find the terminal by:

::::{tab-set} 
:::{tab-item} MacOS

Manually looking through your files for it
* Open `launchpad` -> Look for `terminal`.
* Open `Finder` -> `Applications/` -> `terminal`

* Search 
* Press `cmd`+`[space]`. Then type `terminal`.
:::
:::{tab-item} Windows
To use a Linux terminal on a Windows machine, you will need to install the Ubuntu application. This will differ if you're using Windows 10 or Windows 11.

I will write this up, but here is my reference.

[Install Ubuntu on WSL](https://ubuntu.com/tutorials/install-ubuntu-on-wsl2-on-windows-10#1-overview)
:::
::::

Several data analysis tools and computing servers require proficiency with the command line. It may have a steep learning curve and be a bit confusing initially, but once you get the hang of it. Automation will be E Z!
  - Notation and pre-defined commands will depend on your shell!

Users can send instructions to the computer by running `commands` 
  - Like GUIs, these instructions can be for manipulating files or running software
  - Often, a `command` is an abbreviation of common words (copy = `cp`, move = `mv`)

---

## $SHELL

::::{sidebar}
:::{important}
Essentially, a type of CLI, the choice in `shell` programs dictates how you:
- Interact with the operating system
- Manage workflow and program control
- Combine command line instructions
:::
::::

When you open `terminal`, a `shell` session starts immediately, containing the current state or `environment` 
  - Only one session per shell exists

Shells are programs that understand and execute user commands:
  - interpreting human language (text input) into computer language (output)
  - Various `shells` are available, such as `csh`, `zsh`

**I use `bash` shell, so my notes will only cover `bash`!**

An `interactive prompt` is when users run each "command" line by line. 

:::{note}

Later, we will see that combining multiple command lines into one file is called a "shell `script`."
:::

```{admonition} Example: Bash Shell Commands

In a `shell`, predefined `commands` are computer processes. 
  - `Commands` are typed and interpreted by the computer to run processes
  - Users provide `input` in the form of commands, and the computer `outputs` the result
  - To update the `output`, run the command again.

Some `commands` can be modified by `options` following the command with a hyphen `-`. Others take `arguments` as input. Look at the following examples:

1. [`pwd`](../01-commandline/commands/pwd.md)
2. [`echo`](../01-commandline/commands/echo.md)
3. [`touch`](../01-commandline/commands/touch.md)
3. [`cat`](../01-commandline/commands/cat.md)
4. [`tail`](../01-commandline/commands/tail.md)
5. [`head`](../01-commandline/commands/head.md)
```

---

## Navigating

- Understand the general layout of the `terminal` 
- Compare differences from GUIs like `Finder` or `File Explorer`
- Find your start, current position, and navigate in `terminal`.
- View files/folders.
- Differentiate between absolute and relative paths.

_The default location when you first login is called your "home" directory_

### Where Are We?

```{include} ../01-commandline/commands/pwd.md
:start-after: "# `pwd`"
:heading-offset: 2
```


### What Files/Folders are Here?

```{include} ../01-commandline/commands/ls.md
:start-after: "# `ls`"
:heading-offset: 2
```

### How to Make a New Folder/Directory?

```{include} ../01-commandline/commands/mkdir.md
:start-after: "# `mkdir`"
:heading-offset: 2
```

### Enter/Exit Folders

```{include} ../01-commandline/commands/cd.md
:start-after: "# `cd`"
:heading-offset: 2
```

## What are Paths?

Two types of paths:
1. Absolute - relative to the root directory (e.g., `/home`, `/Users`).
2. Relative - relative to your current working directory.

File or directory references use one of these paths.

---

## File Management

- How to copy, move, rename, and/or delete files?
- Tasks like copying, moving, renaming, and deleting files/folders (`cp`, `mv`, `rm`) need to be typed!

### Copy using `cp` 

```{include} ../01-commandline/commands/cp.md
:start-after: "# `cp`"
:heading-offset: 2
```

### Moving & Renaming with `mv`

```{include} ../01-commandline/commands/mv.md
:start-after: "# `mv`"
:heading-offset: 2
```

### Deleting Files and/or Folders with `rm`

```{include} ../01-commandline/commands/rm.md
:start-after: "# `rm`"
:heading-offset: 2
```

