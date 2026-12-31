# ls

:::{index} ! list files, ! hidden files
:::

## List files and folders

I know I downloaded [`ala.xyz`](../../00-quickstart/07XYZFiles.md).... where did it go??

```bash
ls
```

By default, `ls` lists what's in the current directory. If my file's in another folder, I can give `ls` the path to that folder without changing directories, e.g., `ls ~/Downloads`.

| What I type | What I get |
| --- | --- |
| `ls ..` | What's in the parent directory |
| `ls -d */` | Just the folders matched by `*/` |
| `ls -a` | Hidden files too, e.g., `.bashrc` |
| `ls -l` | More details, including permissions, owner and size |
| `ls -lh` | File sizes I can read in K, M, G, etc. |
| `ls -lt` | Most recently modified files first |
| `ls -ltr` | Same list in reverse order |

I use that last one ALL the time on the supercomputer. The most recently modified file is right above my prompt!

**More notes** · [Commands](toc.md) · [Where am I?](pwd.md) · [Change folders](cd.md) · [Dotfiles](../bash/bash-startup.md)
