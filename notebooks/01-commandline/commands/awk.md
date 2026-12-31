---
keywords: print, column, text, tabulate, table, txt, specific, column, awk
---

# awk

:::{index} ! print column
:::

## Print a column from a file

Say I want the x-coordinate of each oxygen in [`ala.xyz`](../../00-quickstart/07XYZFiles.md).

```bash
awk '$1 == "O" {print $2}' ala.xyz
```

```text
0.27431
-3.70495
```

By default, `awk` treats runs of spaces or tabs as a separator. The first field (`$1`) is the element, so I check if it equals `O`. The second field (`$2`) is the x-coordinate. `$0` gives me the entire line.

## Average a column

```bash
awk '$1 == "O" {sum += $2; n++} END {if (n) print sum/n}' ala.xyz
```

Same two lines, but now I get one number, `-1.71532`. That's the average x-coordinate of those two atoms.

## Change the field separator

If I have a simple comma-separated file, I use `-F` to tell `awk` where one field ends and the next one starts.

```bash
awk -F ',' '{print $5}' results.csv
```

This prints the fifth field. If a quoted value can contain a comma, use a CSV reader instead.

**More notes** · [Commands](toc.md) · [Search for lines](grep.md) · [Sort numbers](sort.md)
