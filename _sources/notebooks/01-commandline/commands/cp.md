# cp

:::{index} ! copy files, ! copy folder
:::

## Copy a file

Before I start editing [`ala.xyz`](../../00-quickstart/07XYZFiles.md), I like to keep a copy of the original.

```bash
cp -i ala.xyz ala-original.xyz
ls -l ala*.xyz
```

The **source** goes first, then the **destination**. I now have two separate files. Changing the coordinates in one won't change them in the other.

:::{caution}
`cp` can overwrite an existing file. I use `-i` to ask me first.
:::

## Copy folders

| What I type | What it does |
| --- | --- |
| `cp -i ala.xyz inputs/` | Copy my file into an existing `inputs` folder |
| `cp -i ../ala.xyz .` | Copy it from the parent directory to *here* (`.`) |
| `cp -Ri inputs inputs-backup` | Copy the whole folder, including the files inside it |

`-R` means *recursive*. In the last example, I'm assuming `inputs-backup` doesn't exist yet. If it already exists as a folder, the copy goes **inside** it.

**More notes** · [Commands](toc.md) · [`mv`](mv.md) · [Copy to a supercomputer](scp.md) · [Sync folders](rsync.md)
