---
keywords: cat, bash
---

# cat

## Print a file in the terminal

If I want to see what's in [`ala.xyz`](../../00-quickstart/07XYZFiles.md), I can just type

```bash
cat ala.xyz
```

I get the atom count, a blank line and 22 lines of coordinates. For something with 22,000 lines, I'll use [`less`](less.md) instead!

## Combine files

`cat` is short for *concatenate*. Give it multiple files and it prints them one after another, in the order you gave it.

```bash
cat day1.txt day2.txt > notes.txt
```

Here I saved the output in a new file. `>` overwrites `notes.txt` if it already exists. Don't use one of the input filenames for the output!!

**More notes** · [Commands](toc.md) · [First few lines](head.md) · [Last few lines](tail.md) · [Redirection in Bash](../bash/bash.md)
