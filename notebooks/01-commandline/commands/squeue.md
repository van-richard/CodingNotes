# squeue

:::{index} ! job status
:::

## Check job status in the Slurm queue

Is my job running yet??

```bash
squeue -u "$USER"
```

`-u` limits the list to one user. On the cluster, `$USER` is my username. Here's an example of the columns I check first.

```text
JOBID    NAME   ST   TIME   NODELIST(REASON)
12345    ala    PD   0:00   (Priority)
```

- `JOBID` is the number I got from `sbatch`.
- `ST` is the state. `PD` means pending and `R` means running.
- The last column shows a reason my job is waiting or the name of the node(s) it's running on.

For just one job, I can use `squeue -j 12345`. If it disappears from the queue, I check the output and error files. A failed job can disappear too!

**More notes** · [Commands](toc.md) · [Submit a job](sbatch.md) · [Read the output](tail.md) · [`scancel`](scancel.md)
