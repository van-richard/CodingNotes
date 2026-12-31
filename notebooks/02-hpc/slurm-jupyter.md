# Run Jupyter remotely

I want to run JupyterLab on a compute node, but open it in the browser on my laptop. For this example, I'm using Pete as the login host. Check that your cluster allows you to `ssh` from the login node to the compute node while your job is running.

## On the supercomputer

First, make a private folder for your script and Slurm logs. Jupyter puts a login token in the log, so keep that file to yourself!!

```bash
mkdir -m 700 ~/jupyter
cd ~/jupyter
```

Save the following as `jupyter.slurm`. Change the partition, resources and login host for your cluster.

```{code-block} bash
:caption: jupyter.slurm

#!/bin/bash
#SBATCH --partition=batch
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=8
#SBATCH --mem=30G
#SBATCH --output=%j.out
#SBATCH --error=%j.err
#SBATCH --time=12:00:00
#SBATCH --job-name=j

node=$(hostname -s)
user=$(whoami)
cluster="pete.hpc.okstate.edu"
port=8969

# Print the command to run on your laptop
echo "ssh -N -o ExitOnForwardFailure=yes -L 127.0.0.1:${port}:127.0.0.1:${port} -J ${user}@${cluster} ${user}@${node}"

# Start JupyterLab in your home directory
cd "$HOME" || exit 1
jupyter lab --no-browser --ip=127.0.0.1 --port="$port" --ServerApp.port_retries=0
```

Activate the conda environment where you installed JupyterLab, then submit the job from `~/jupyter`.

```bash
sbatch jupyter.slurm
squeue -u "$USER"
```

Say `sbatch` printed `Submitted batch job 12345`. Once the job starts, you'll have `12345.out` and `12345.err`. Use **your** job number!

## On your laptop

1. Open a new terminal tab on your laptop. **Don't ssh into the cluster yet!**
2. Copy the entire `ssh` command from `12345.out` into the new tab and run it. This opens a tunnel through the login node to your compute node. After logging in, you might see absolutely nothing. That's fine! Leave this tab open.
3. Back in the first tab on the supercomputer, open `12345.err` with `less`. Find the URL starting with `http://127.0.0.1:8969/`. Copy the whole URL, including the token Jupyter generated, into your laptop's browser.

If port `8969` is already in use, cancel the job, change `port` in your script and submit again.

When you're done, run `scancel 12345` on the supercomputer and press `Ctrl+C` in the tunnel tab. Closing your browser alone won't stop the Slurm job!
