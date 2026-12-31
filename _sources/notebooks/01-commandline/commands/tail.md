# tail

:::{index} ! last lines, ! watch output
:::

## Show the last lines of a file

Did my calculation finish? The first thing I usually check is the end of the output file.

```bash
tail -n 5 12345.out
```

That's the last 5 lines. Leave off `-n 5` and you get the last 10. Use the name of *your* output file!

## Follow a running job

```bash
tail -f 12345.out
```

`-f` keeps the file open and prints new lines as they're written. **Press `Ctrl` + `C` to stop watching.** If you submitted the job with `sbatch`, this stops `tail`. It doesn't cancel your job!

**More notes** · [Commands](toc.md) · [First few lines](head.md) · [Search a log](grep.md) · [Check job status](squeue.md)
