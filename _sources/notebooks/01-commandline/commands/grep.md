# grep

:::{index} ! find text, ! search file
:::

## Find text in a file

Where are the two oxygen atoms in [`ala.xyz`](../../00-quickstart/07XYZFiles.md)? I can search for lines that **start with** the letter `O` followed by a space.

```bash
grep -n '^O ' ala.xyz
```

```text
10:O          0.27431       -0.56825        0.48031
11:O         -3.70495        1.85032       -0.89391
```

`^` means the beginning of the line. `-n` prints the line numbers. These are **lines 10 and 11**, corresponding to **atoms 8 and 9**. Remember the atom count and blank comment line?

## Search a log for errors

| What I type | What it does |
| --- | --- |
| `grep -i 'error' 12345.out` | Ignore uppercase and lowercase |
| `grep -B 2 -A 3 'ERROR' 12345.out` | Include 2 lines before and 3 after a match |
| `grep -c 'ERROR' 12345.out` | Count matching lines |
| `grep -v 'WARNING' 12345.out` | Print lines that don't match |
| `grep -F 'ala.xyz' 12345.out` | Look for the literal text, period and all |
| `grep -rnI 'ERROR' results/` | Search the folder and subfolders, skipping binary files |

My favorite part is I can pass these results to another command. This gives me the last 5 lines that mention an error.

```bash
grep -i 'error' 12345.out | tail -n 5
```

**More notes** · [Commands](toc.md) · [Print columns](awk.md) · [Replace text](sed.md) · [Pipes](../bash/bash.md)
