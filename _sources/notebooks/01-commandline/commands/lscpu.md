---
keywords: core, thread, cpu, count
---

# lscpu

## Count CPU cores and threads on Linux

How many CPUs does this computer have? Depends on what you mean by CPU...

```bash
LC_ALL=C lscpu | grep -E '^CPU\(s\):|^Thread|^Core|^Socket'
```

`LC_ALL=C` gives me the English labels for this command so `grep` can find them. On a machine with 2 sockets, 16 cores per socket and 2 threads per core, I can work out both numbers.

- 2 × 16 = 32 physical cores
- 32 × 2 = 64 logical CPUs

On a cluster I check which machine I'm on with `hostname` first. The number of CPUs on that machine can be much larger than the number Slurm assigned my job!

**More notes** · [Commands](toc.md) · [Check partitions](sinfo.md) · [Slurm scripts](../../02-hpc/slurm.md)
