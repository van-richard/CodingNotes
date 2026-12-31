# sed

:::{index} ! replace text
:::

## Find and replace text in a file

Say I copied {download}`job.slurm <../../../static/commandline/job.slurm>` and forgot to change the time limit.... again.

```bash
sed 's/00:05:00/00:15:00/' job.slurm
```

`s` means *substitute*. Look for `00:05:00` and replace it with `00:15:00`. This prints the result to the terminal and leaves `job.slurm` alone.

If that looks right, I can save it to a **different** file. Check that you don't need the old contents of `longer.slurm` first. `>` will overwrite them!

```bash
sed 's/00:05:00/00:15:00/' job.slurm > longer.slurm
```

## Replace every occurrence

| Expression | What happens on each line |
| --- | --- |
| `'s/old/new/'` | Replace the first match |
| `'s/old/new/g'` | Replace every match |
| `'/old/d'` | Leave out the entire line if it contains `old` |

:::{dropdown} Using variables and more than one substitution

```bash
name=alanine
sed -e "s/--job-name=ala/--job-name=$name/" -e 's/00:05:00/00:15:00/' job.slurm
```

I used double quotes so Bash could expand `$name`. The second `-e` gives `sed` another instruction. This time I'm changing the job name AND the time limit.
:::

If you see `sed -i` in somebody's script, be careful. It edits the file in place and the syntax varies between macOS and GNU sed on Linux or WSL.

**More notes** · [Commands](toc.md) · [Find text](grep.md) · [Make a backup](cp.md) · [Edit in Vim](../vim/vi.md)
