---
keywords: SLURM, hpc, cluster
---

# sinfo

## Check Slurm partitions and available nodes

What do I put after `#SBATCH --partition=` in my job script?

```bash
sinfo
```

Look at the `PARTITION` column. A partition is a group of compute nodes. If you see a `*` after the name, that's the default partition. Leave off the `*` in your script!

To look for idle nodes, I can filter the output.

```bash
sinfo | grep idle
```

Seeing an idle node doesn't guarantee my job can run on it. Check which partitions your account can use and what resources your job needs.

**More notes** · [Commands](toc.md) · [Slurm scripts](../../02-hpc/slurm.md) · [Check job status](squeue.md)
