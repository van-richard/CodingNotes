# GNU Parallel

(more-parallel-windows)=
## Parallel umbrella sampling windows for MD simulations

I have 43 windows, `00` through `42`. Each simulation uses 8 threads. Slurm gave me 32 CPUs on one node. How many windows can I run at once??

**4.** Here's how I check what GNU Parallel is going to run before I submit anything.

```bash
seq -w 0 42 | parallel --dry-run --jobs 4 bash runmd.sh {}
```

```text
bash runmd.sh 00
bash runmd.sh 01
bash runmd.sh 02
...
bash runmd.sh 42
```

[`seq -w`](../01-commandline/commands/seq.md) keeps my leading zeros. `{}` gets replaced with a window number. [`--dry-run`](https://www.gnu.org/software/parallel/parallel.pdf) prints all 43 commands. No simulations running yet!

(more-parallel-cpus)=
## How many jobs fit on one node?

I divide the CPUs **Slurm gave me** by the number of threads each simulation actually uses.

| CPUs allocated | Threads per window | Windows at a time |
| --- | --- | --- |
| 32 | 8 | 4 |
| 32 | 12 | 2 |
| 32 | 40 | 0. Change the request or use fewer threads! |

Bash drops the remainder for me. I still need to check for zero because `parallel --jobs 0` means **as many jobs as possible**. I really don't want to start all 43 simulations at once!!

## Running Parallel on HPCs

Here's my [Slurm script](../02-hpc/slurm.md). Change the partition, time limit and module name for your cluster. I'm assuming each window is independent, fits in memory and uses a program that respects `OMP_NUM_THREADS`. My `runmd.sh` takes the window number as its first argument and writes to that window's own folder.

```{code-block} bash
:caption: windows.slurm

#!/bin/bash
#SBATCH -p long
#SBATCH -t 5-00:00:00
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=32
#SBATCH --output=%j.out
#SBATCH --error=%j.err
#SBATCH --job-name=windows

set -eo pipefail
module load parallel

w_i=0
w_f=42
export OMP_NUM_THREADS=8
jobs=$((SLURM_CPUS_PER_TASK / OMP_NUM_THREADS))
if (( jobs < 1 )); then
    echo "I need at least $OMP_NUM_THREADS CPUs to run one window!" >&2
    exit 1
fi

date
seq -f "%02g" "$w_i" "$w_f" | parallel --jobs "$jobs" bash runmd.sh {}
date
```

I use `%02g` here so even if I change `w_f` to 3 for a test, I still get `00`, `01`, `02` and `03`. With `-w`, the width would change with the last number!

From the folder with `windows.slurm` and `runmd.sh` I'd use `sbatch windows.slurm`. One Slurm job, up to four simulations at a time. As soon as one finishes, GNU Parallel can start another one. If the windows need the previous simulation's final coordinates, I'd stick with a [loop](../01-commandline/bash/bash-loops.md).

:::{dropdown} Do I even have GNU Parallel?

```bash
command -v parallel
parallel --version
```

Look for **GNU parallel**. If it's missing on a cluster, check `module avail parallel` or, with Lmod, `module spider parallel`. Use the exact [module name](../02-hpc/module-overview.md) from your center.

To install my own copy, I download a release from [GNU Parallel](https://www.gnu.org/software/parallel/) and extract the archive. From inside the extracted source folder, on a machine where I can compile software, I use

```bash
./configure --prefix="$HOME/Programs" && make && make install
"$HOME/Programs/bin/parallel" --version
```

In that case, I'd replace `module load parallel` in the script with `export PATH="$HOME/Programs/bin:$PATH"`.
:::

**More notes** · [Bash loops](../01-commandline/bash/bash-loops.md) · [Slurm](../02-hpc/slurm.md) · [GNU Parallel tutorial](https://www.gnu.org/software/parallel/parallel_tutorial.pdf)
