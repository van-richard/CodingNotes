# sort

## Sort numbers and text

Why is 10 before 2??

```bash
printf '%s\n' 10 2 1 | sort
```

By default, `sort` compares the text on each line. I get `1`, `10`, then `2`. Add `-n` to compare the numbers instead.

```bash
printf '%s\n' 10 2 1 | sort -n
```

Now I get `1`, `2`, `10`. Use `-nr` for the reverse order.

## Sort a column

If the second column in `distances.txt` contains distances in Å, I can print the 5 rows with the largest distances.

```bash
sort -k2,2nr distances.txt | head -n 5
```

Here I'm assuming there's no header and the columns are separated by spaces or tabs.

**More notes** · [Commands](toc.md) · [Print a column](awk.md) · [First few lines](head.md)
