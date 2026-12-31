# seq

## Generate a sequence of numbers

I want my simulation folders numbered from 0 through 99. That's 100 folders!

```bash
seq -w 0 99
```

`-w` gives the numbers the same width, so I get `00`, `01`, ..., `99`. This only prints the names. It doesn't make the directories.

## Change the increment

```bash
seq 0 5 20
```

This prints `0`, `5`, `10`, `15` and `20` on separate lines. Leave out the middle number and the increment defaults to 1.

**More notes** · [Commands](toc.md) · [Bash loops](../bash/bash-loops.md) · [Make directories](mkdir.md)
