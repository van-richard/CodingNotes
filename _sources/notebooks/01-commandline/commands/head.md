# head

:::{index} ! first lines
:::

## Show the first lines of a file

I just want the number of atoms in [`ala.xyz`](../../00-quickstart/07XYZFiles.md). Do I need to open up the whole thing??

```bash
head -n 1 ala.xyz
```

```text
22
```

`head` prints the first 10 lines by default. `-n 1` gives me just the first one. To see the first atom as well, try `head -n 3 ala.xyz`. Remember that blank comment line?

**More notes** · [Commands](toc.md) · [Last few lines](tail.md) · [Read a file](less.md)
