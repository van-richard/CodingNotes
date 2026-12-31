# Text Editors

So how do we make, edit, or even begin to visualize files?

Think of `Notepad` or `TextEdit`. For a simulation, I'm usually making a plain text file with instructions for a program. I can open that file with a text editor, change a number, save it, and run the program again.

On a supercomputer, I'm already in the terminal. It's convenient to use a text editor right there. You have several options, like `nano`, `emacs`, and `vi/vim`. Personally, I prefer `vi/vim` since I learned this first, but feel free to explore what works best for you!

## vi/vim

The first time you open `vi` and start typing, you might think you broke something.

For now, you only need to recognize two modes.

- **Normal mode** is where you start. The keys do things! For example, `i` switches to Insert mode.
- **Insert mode** is where you type your text. Press `Esc` to go back to Normal mode.

## How to Use vi/vim?

Here's the entire process. I want to make a file called `notes.txt`, type one line, save it and check what's in it.

<figure class="qs-video">
  <video controls playsinline preload="metadata">
    <source src="../../_static/videos/quickstart-vim.mp4" type="video/mp4">
    <a href="../../_static/videos/quickstart-vim.mp4">Download the video (MP4)</a>
  </video>
  <figcaption>Watch where I type <code>vi notes.txt</code> (the shell) and where I type <code>:wq</code> (inside Vim). Once I’m back at the prompt, <code>cat notes.txt</code> prints the line I saved.</figcaption>
</figure>

`vi notes.txt` opens the file if it exists. If it doesn't, the first time I save it, I make a new file.

## Save & Quit

**How do I get out of this thing??** Press `Esc` first, type one of these (including the `:`), then hit `Enter`.

| Inside Vim | What happens |
| --- | --- |
| `:w` | Save and keep editing |
| `:wq` | Save and quit |
| `:q` | Quit if I don't have unsaved changes |
| `:q!` | Quit and **discard** my unsaved changes |

If you're just looking at somebody else's file, [`less`](../01-commandline/commands/less.md) is a lot easier. Remember, just `q` for that one!

**More notes** · [My vi/vim cheat sheet](../01-commandline/vim/vi.md) · [Supercomputers](03Supercomputer.md)
