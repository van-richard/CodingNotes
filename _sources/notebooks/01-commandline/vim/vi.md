# `vi/vim`: Text Editing

I can type out an entire job script in Vim and still spend a ridiculous amount of time trying to move the cursor to the one number I need to change....

In [Quickstart](../../00-quickstart/02vim.md) we made a file, typed a line and got out of Vim. Here I want to edit a file I already have, without reaching for my mouse.

**Just trying to quit??** Press `Esc`. Type `:wq` to save and quit or `:q` to quit if you haven't changed anything. Press `Enter`. If you want to **throw away your unsaved changes**, use `:q!`.

## Which mode am I in?

`vi` is the older editor. `vim` stands for *Vi IMproved*. On some computers `vi` opens Vim, on others you'll get a different editor. I used [Vim](vi-9.md) for these videos.

:::{figure} ../../../static/images/cli-vim-modes.svg
:width: 100%
:alt: From Normal mode, i enters Insert, v or V enters Visual, and a colon enters Command-line mode. Esc returns to Normal.

Say I type `j`. In Normal mode I move down a line. In Insert mode I get a `j`. When in doubt, hit `Esc` first!!
:::

## My job ran out of time

Here's my example {download}`job.slurm <../../../static/commandline/job.slurm>`. I asked for 5 minutes. Let's change that to 15.

```{literalinclude} ../../../static/commandline/job.slurm
:language: bash
:emphasize-lines: 3
```

From the folder where you saved the file, type `ls` and check the filename. Then type this **at the shell prompt**.

```bash
vim job.slurm
```

Wait.... my file is empty?? If Vim says `[New File]`, type `:q` and press Enter. Check `pwd` and `ls` again. I probably misspelled the filename or I'm in the wrong folder!

Everything below happens **inside Vim**. Each video starts with a fresh copy of that 5 minute script. We're just editing a file. You don't have to submit a job or log into a supercomputer!

### Where is that line again??

<figure class="qs-video cli-video vim-video">
  <video controls playsinline preload="metadata">
    <source src="../../../_static/videos/cli-vim-find.mp4" type="video/mp4">
    <a href="../../../_static/videos/cli-vim-find.mp4">Download the video (MP4)</a>
  </video>
  <figcaption>I jump to the bottom and back to the top, then search for <code>time</code>. There’s only one time limit, so I search for <code>SBATCH</code> to show you how to move between matches.</figcaption>
</figure>

| In Normal mode | What happens |
| --- | --- |
| `G` / `gg` | Jump to the last / first line of the file |
| `/time` then `Enter` | Search forward for `time` |
| `?time` then `Enter` | Search backward |
| `n` / `N` | Repeat the search in the same / opposite direction |
| `:3` then `Enter` | Go straight to line 3 |

### How do I change just the minutes?

<figure class="qs-video cli-video vim-video">
  <video controls playsinline preload="metadata">
    <source src="../../../_static/videos/cli-vim-edit.mp4" type="video/mp4">
    <a href="../../../_static/videos/cli-vim-edit.mp4">Download the video (MP4)</a>
  </video>
  <figcaption>I search for <code>05</code> and type <kbd>c</kbd> <kbd>i</kbd> <kbd>w</kbd>. Now I can type <code>15</code>, press Esc and save with <code>:w</code> and Enter.</figcaption>
</figure>

`ciw` means **change inner word**. Here, the colons on either side of `05` separate the minutes from the hours and seconds. I can replace just those two digits. Vim puts me in Insert mode for the replacement, so I don't have to hit `i` again!

| What I type | What it does |
| --- | --- |
| `i` / `a` | Insert before / after the cursor |
| `o` / `O` | Open a new line below / above me and start typing |
| `Esc` | Get back to Normal mode |
| `:w` then `Enter` | Save and keep editing |

### oh shit.... undo

<figure class="qs-video cli-video vim-video">
  <video controls playsinline preload="metadata">
    <source src="../../../_static/videos/cli-vim-undo.mp4" type="video/mp4">
    <a href="../../../_static/videos/cli-vim-undo.mp4">Download the video (MP4)</a>
  </video>
  <figcaption>I accidentally deleted the whole time limit with <code>dd</code>. Watch line 3 as I undo, redo, and undo again.</figcaption>
</figure>

- `dd` deletes the current line.
- `u` undoes my last change.
- `Ctrl+R` redoes it. Remember how [the same shortcut in Bash](../bash/bash.md) searched my history?

### Copy and paste without a mouse

<figure class="qs-video cli-video vim-video">
  <video controls playsinline preload="metadata">
    <source src="../../../_static/videos/cli-vim-copy.mp4" type="video/mp4">
    <a href="../../../_static/videos/cli-vim-copy.mp4">Download the video (MP4)</a>
  </video>
  <figcaption>I find <code>hostname</code>, select that line and <code>pwd</code>, then copy both to the bottom of the file. I use <code>u</code> to get rid of the extra copy.</figcaption>
</figure>

| What I type | What I just did |
| --- | --- |
| `/hostname` then `Enter` | Found the first line I want |
| `V` | Selected the entire line (capital V!!) |
| `j` | Extended the selection down one line |
| `y` | Copied the selection. Vim calls this *yank*. |
| `G` then `p` | Went to the last line and pasted below it |

To copy just one line, I can skip the selection and type `yy`. These copies stay in Vim's registers. If I'm connected over SSH, I can do the whole thing on the remote computer.

## My cheat sheet

:::{dropdown} Getting around in Normal mode

| Keys | Movement |
| --- | --- |
| `h` `j` `k` `l` | Left, down, up, right (the arrow keys usually work too!) |
| `w` / `b` | Forward / backward by a word |
| `0` / `$` | Beginning / end of the line |
| `H` `M` `L` | Top, middle, bottom of the visible screen |
| `Ctrl+D` / `Ctrl+U` | Half a screen down / up |
| `Ctrl+F` / `Ctrl+B` | A screen forward / backward |

Try putting a number in front of a movement. `5j` moves me down 5 lines.
:::

:::{dropdown} Visual mode

- `v` selects characters.
- `V` selects entire lines.
- `Ctrl+V` selects a rectangular block. Some terminals use this shortcut for pasting. In Vim you can also try `Ctrl+Q` if your terminal passes it through.

Use the movement keys to extend the selection, then `y` to copy, `d` to cut, or `Esc` to cancel.
:::

:::{dropdown} Search and replace

Press `Esc` first, then type one of these and press `Enter`.

| Command | Where I replace `foo` with `bar` |
| --- | --- |
| `:s/foo/bar/` | First match on this line |
| `:s/foo/bar/g` | All matches on this line |
| `:%s/foo/bar/gc` | All lines, asking me about each match |
| `:'<,'>s/foo/bar/g` | All matches on the selected lines |

The `c` at the end asks for confirmation. Type `y` for yes, `n` for no or `q` to stop. After selecting lines with `V`, Vim fills in `'<,'>` for me as soon as I type `:`.
:::

:::{dropdown} Line numbers, highlights and help

| Command | What it does |
| --- | --- |
| `:set number` | Display line numbers without changing the file |
| `:set nonumber` | Hide them |
| `:set number!` | Toggle them |
| `:set hlsearch` | Highlight search matches |
| `:nohlsearch` | Clear the current highlighting until the next search |
| `:help iw` | Look up “inner word” in Vim's help. Use `:q` to close the help window. |

Want line numbers every time you start Vim? Here's [my `.vimrc`](vi-vimrc.md).
:::

So I saved the new time limit. How do I get the old version back a week from now? This is where I use [Git](../git/git.md)!

**More notes** · [Check for Vim](vi-9.md) · [My dotfile](vi-vimrc.md) · [Slurm scripts](../../02-hpc/slurm.md)
