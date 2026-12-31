---
keywords: SLURM, hpc
---

# sbatch

:::{index} ! submit job
:::

## Submit a job to Slurm

Here's a sample {download}`job.slurm <../../../static/commandline/job.slurm>`. Before submitting anything, I check [which Slurm options](../../02-hpc/slurm.md) my cluster requires and make sure [`ala.xyz`](../../00-quickstart/07XYZFiles.md) and the script are in the same folder on the cluster.

Once I've logged in and changed to that folder, I can submit the job.

```bash
sbatch job.slurm
```

For example, Slurm might print the following message.

```text
Submitted batch job 12345
```

That means Slurm accepted the job. It could still be waiting in the queue! I use the job ID (`12345` in this example) to [check on it](squeue.md).

If my script says `#SBATCH --output=%j.out`, my output file will be called `12345.out`. The `%j` gets replaced by the job ID.

**More notes** · [Commands](toc.md) · [Upload the files](scp.md) · [Job status](squeue.md) · [`scancel`](scancel.md)
