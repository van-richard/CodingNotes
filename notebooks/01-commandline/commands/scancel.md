---
keywords: SLURM, hpc
---

# scancel

:::{index} ! cancel job
:::

## Cancel a job in Slurm

I just submitted my job and realized I gave it the wrong input file. Of course I noticed this *after* I hit Enter...

First I check the queue on the cluster.

```bash
squeue -u "$USER"
```

Check the **job ID** and the **job name**. If the one I want to stop is job `12345`, I'd type `scancel 12345`. Replace that number with your own job ID!!

This works for pending and running jobs. I check `squeue -u "$USER"` again afterwards. It can take a little while for the job to disappear.

**More notes** · [Commands](toc.md) · [Check job status](squeue.md) · [Submit a job](sbatch.md)
