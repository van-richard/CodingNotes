# tar

## Create a compressed archive

If I'm sending you an entire project, it's a lot easier to give you one file. `tar` stands for *tape archive*. I still use it even though I don't have any tapes...

From the folder **containing** `simple/`, I can create a new archive.

```bash
tar -czvf simple.tar.gz simple/
```

`c` creates the archive, `z` uses gzip, `v` prints the filenames and `f` tells `tar` the name of the archive. Pick a new name so you don't overwrite an existing archive!

## List and extract files

I like to check what's inside an archive **before** unpacking it. `t` lists the contents and `x` extracts them. Extract into an empty folder so you don't overwrite your own files.

| Archive | List contents | Extract files |
| --- | --- | --- |
| `.tar` | `tar -tf file.tar` | `tar -xf file.tar` |
| `.tar.gz` | `tar -tzf file.tar.gz` | `tar -xzf file.tar.gz` |
| `.tar.bz2` | `tar -tjf file.tar.bz2` | `tar -xjf file.tar.bz2` |
| `.tar.xz` | `tar -tJf file.tar.xz` | `tar -xJf file.tar.xz` |

See that last one? That's the format I used for `simple.tar.xz` in the [alanine dipeptide tutorial](../../04-simulation/simple.md).

**More notes** · [Commands](toc.md) · [Transfer files](scp.md) · [Make a folder](mkdir.md)
