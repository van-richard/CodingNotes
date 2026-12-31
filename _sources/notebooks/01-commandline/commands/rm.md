# rm

:::{index} ! delete file
:::

## Delete a file

:::{caution}
`rm` skips the Trash. I double check which folder I'm in AND which files I'm about to delete. Especially on a supercomputer!!
:::

Say I made a scratch copy called `ala-test.xyz`. Before I remove it, I check where I am and look at the file details.

```bash
pwd
ls -l ala-test.xyz
```

If this is the copy I meant to delete, I'd use `rm -i ala-test.xyz`. The `-i` option asks for confirmation. Type `n` and press `Enter` to keep the file.

What if I made two copies?? I can give `rm -i` both filenames. It'll ask me about each file separately.

## Remove a directory

- For an empty directory, I use `rmdir`. It'll complain if there's anything inside.
- `rm -r` also deletes the contents, including hidden files and subfolders.
- `-f` skips confirmation prompts. Be careful with commands copied from somebody else's notes (including mine...).

**More notes** · [Commands](toc.md) · [List hidden files](ls.md) · [Move a file](mv.md) · [Keep a copy](cp.md)
