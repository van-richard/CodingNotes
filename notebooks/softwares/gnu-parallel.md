# GNU Parallel 

```{sidebar}
:class: margin

If you write loops in shell, GNU parallel can replace them (while being faster)!
```

- Tool for executing jobs in parallel on one or more computer

- Jobs can be single commands, scripts or parallelized jobs themselves

- Helpful for running repetitive tasks or utilizing computing resources better

## Running Parallel on HPCs

- Most clusters should have one installed, check with `module av` or `module spider parallel`, if available then `module load`

- You can also install your own. Here is an example, installed into `~/Programs`

    1) Vist the GNU website [https://www.gnu.org/software/parallel/](https://www.gnu.org/software/parallel/)
    2) Find the download links HTTPS, HTTP, FTP
    3) Right-click and copy the link
    4) In Terminal, login to the cluster and navigate to `cd ~/Programs`
    5) Copy the link here with `wget WWW....`
    6) Decompress the folder with `tar xf parallel-202...`
    7) Go to the directory with `cd parallel-202...` and configure `./configure --prefix="$HOME/Programs" && make && make install`

## Parallel Umbrella Sampling Windows for MD Simulations

Here, I have 32 CPUs on one node and each simulation uses 8 threads. How many windows can I run at once? 4!

My `runmd.sh` takes the window number (`00`, `01`, ..., `42`) as its first argument. This example assumes each simulation uses `OMP_NUM_THREADS` and writes to its own folder.

```bash
#!/bin/bash
#SBATCH -p long
#SBATCH -t 5-00:00:00
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=32
#SBATCH --output=%j.out
#SBATCH --error=%j.err
#SBATCH --job-name=windows

set -e
date
module load parallel

w_i=0   # First window
w_f=42  # Last window
export OMP_NUM_THREADS=8
jobs=$((SLURM_CPUS_PER_TASK / OMP_NUM_THREADS))
if (( jobs < 1 )); then
    echo "I need at least $OMP_NUM_THREADS CPUs to run one window!" >&2
    exit 1
fi

seq -f "%02g" "$w_i" "$w_f" | parallel --jobs "$jobs" bash runmd.sh {}

date
```

